"""
Configuration FTP Hostinger — aucun mot de passe dans le dépôt.

Ordre de chargement des secrets (mot de passe) :
  1. Variables d'environnement déjà définies dans le shell (export FTP_PASSWORD=…)
  2. ~/.config/darneo/ftp.env — une fois pour toutes les machines (hors dépôt)
  3. Fichier .env à la racine du projet (ignoré par git) ; écrase les clés présentes
  4. ftp_config_local.py (ignoré par git)

Hôte / utilisateur : env, puis ftp_config_local, puis défauts DARNÉO.
"""
import os

_BASE = os.path.dirname(os.path.abspath(__file__))
REMOTE_DIR_DEFAULT = "public_html"

_GLOBAL_ENV = os.path.join(os.path.expanduser("~"), ".config", "darneo", "ftp.env")

# Hébergement Hostinger DARNÉO (public ; le secret = uniquement le mot de passe FTP)
_DEFAULT_HOST = "82.25.113.84"
_DEFAULT_USER = "u573339275.darneo.ma"


def _parse_env_lines(lines):
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            yield key, val


def _load_env_file(path, *, overwrite=False):
    """Charge KEY=VAL. Si overwrite=False, ne remplit que les clés absentes de os.environ."""
    if not os.path.isfile(path):
        return
    try:
        with open(path, encoding="utf-8") as f:
            for key, val in _parse_env_lines(f):
                if overwrite or key not in os.environ:
                    os.environ[key] = val
    except OSError:
        pass


def _load_all_dotenv():
    """Global (soft) puis .env projet (overwrite des clés du fichier)."""
    _load_env_file(_GLOBAL_ENV, overwrite=False)
    project_env = os.path.join(_BASE, ".env")
    _load_env_file(project_env, overwrite=True)


def _from_local_file():
    try:
        from ftp_config_local import LOCAL
    except ImportError:
        return None
    if isinstance(LOCAL, dict):
        return {
            "host": (LOCAL.get("host") or "").strip(),
            "user": (LOCAL.get("user") or "").strip(),
            "password": (LOCAL.get("password") or "").strip(),
            "remote_dir": (LOCAL.get("remote_dir") or REMOTE_DIR_DEFAULT).strip(),
        }
    return None


def get_ftp_config():
    _load_all_dotenv()
    local = _from_local_file()

    host = (
        os.environ.get("FTP_HOST", "").strip()
        or (local and local["host"])
        or _DEFAULT_HOST
    )
    user = (
        os.environ.get("FTP_USER", "").strip()
        or (local and local["user"])
        or _DEFAULT_USER
    )
    password = os.environ.get("FTP_PASSWORD", "").strip() or (
        local and local["password"]
    ) or ""
    remote_dir = (
        os.environ.get("FTP_REMOTE_DIR", "").strip()
        or (local and local["remote_dir"])
        or REMOTE_DIR_DEFAULT
    )

    if not password:
        raise RuntimeError(
            "Mot de passe FTP manquant. Avant la refonte sécurité, il était dans ftp_config.py ; "
            "il faut maintenant une seule fois : "
            "~/.config/darneo/ftp.env avec FTP_PASSWORD=…, ou .env à la racine (voir .env.example), "
            "ou ftp_config_local.py (voir ftp_config.example.py), ou export FTP_PASSWORD dans le terminal."
        )

    return {
        "host": host,
        "user": user,
        "password": password,
        "remote_dir": remote_dir or REMOTE_DIR_DEFAULT,
    }


def __getattr__(name):
    if name == "FTP_CONFIG":
        return get_ftp_config()
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
