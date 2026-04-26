<?php
/**
 * Estimation de coût rénovation — IA (OpenAI) si clé configurée, sinon fourchette heuristique.
 * POST JSON : surface, project_type, scopes[], finish, city, notes, lang
 */
header('Content-Type: application/json; charset=utf-8');
$origin = isset($_SERVER['HTTP_ORIGIN']) ? (string) $_SERVER['HTTP_ORIGIN'] : '';
if (preg_match('#^https://(www\.)?darneo\.ma$#i', $origin)) {
    header('Access-Control-Allow-Origin: ' . $origin);
    header('Vary: Origin');
}
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['ok' => false, 'error' => 'method_not_allowed']);
    exit;
}

$raw = file_get_contents('php://input');
$data = json_decode($raw, true);
if (!is_array($data)) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'invalid_json']);
    exit;
}

$surface = isset($data['surface']) ? (float) $data['surface'] : 0;
$lang = isset($data['lang']) && $data['lang'] === 'ar' ? 'ar' : 'fr';
$projectType = isset($data['project_type']) ? preg_replace('/[^a-z_]/i', '', (string) $data['project_type']) : 'apartment';
$scopes = isset($data['scopes']) && is_array($data['scopes']) ? $data['scopes'] : [];
$finish = isset($data['finish']) ? (string) $data['finish'] : 'medium';
$city = isset($data['city']) ? mb_substr(trim((string) $data['city']), 0, 120) : '';
$notes = isset($data['notes']) ? mb_substr(trim((string) $data['notes']), 0, 4000) : '';

if ($surface < 8 || $surface > 5000) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'invalid_surface']);
    exit;
}

$configPath = __DIR__ . '/config-estimate.local.php';
$apiKey = '';
$model = 'gpt-4o-mini';
if (is_readable($configPath)) {
    $cfg = include $configPath;
    if (is_array($cfg)) {
        if (!empty($cfg['openai_api_key'])) {
            $apiKey = (string) $cfg['openai_api_key'];
        }
        if (!empty($cfg['openai_model'])) {
            $model = (string) $cfg['openai_model'];
        }
    }
}
if ($apiKey === '' && getenv('DARNEO_OPENAI_KEY')) {
    $apiKey = (string) getenv('DARNEO_OPENAI_KEY');
}

$heuristic = darneo_heuristic_estimate($surface, $projectType, $scopes, $finish);

if ($apiKey !== '') {
    $ai = darneo_openai_estimate($apiKey, $model, $surface, $projectType, $scopes, $finish, $city, $notes, $lang, $heuristic);
    if ($ai !== null) {
        echo json_encode([
            'ok' => true,
            'mode' => 'ai',
            'min_mad' => $ai['min_mad'],
            'max_mad' => $ai['max_mad'],
            'text' => $ai['text'],
            'disclaimer' => $ai['disclaimer'],
        ]);
        exit;
    }
}

echo json_encode([
    'ok' => true,
    'mode' => 'heuristic',
    'min_mad' => $heuristic['min_mad'],
    'max_mad' => $heuristic['max_mad'],
    'text' => $heuristic['text_' . $lang],
    'disclaimer' => $heuristic['disclaimer_' . $lang],
]);

/**
 * @param list<string> $scopes
 * @return array{min_mad:float,max_mad:float,text_fr:string,text_ar:string,disclaimer_fr:string,disclaimer_ar:string}
 */
function darneo_heuristic_estimate(float $surface, string $projectType, array $scopes, string $finish): array
{
    $typeMult = [
        'apartment' => 1.0,
        'villa' => 1.12,
        'commercial' => 1.18,
        'office' => 1.08,
    ];
    $tm = $typeMult[$projectType] ?? 1.0;

    $finishMult = [
        'standard' => 0.88,
        'medium' => 1.0,
        'high' => 1.22,
    ];
    $fm = $finishMult[$finish] ?? 1.0;

    $scopeBoost = 1.0;
    $scopeLabels = [
        'full_reno' => 0.35,
        'kitchen' => 0.12,
        'bathroom' => 0.1,
        'flooring' => 0.08,
        'paint' => 0.06,
        'electric' => 0.08,
        'plumbing' => 0.08,
        'facade' => 0.12,
        'extension' => 0.18,
    ];
    foreach ($scopes as $s) {
        $k = is_string($s) ? preg_replace('/[^a-z_]/i', '', $s) : '';
        if (isset($scopeLabels[$k])) {
            $scopeBoost += $scopeLabels[$k];
        }
    }
    $scopeBoost = min($scopeBoost, 2.0);

    $lowPerM2 = 240 * $tm * $fm * $scopeBoost;
    $highPerM2 = 580 * $tm * $fm * $scopeBoost;

    $minMad = round($surface * $lowPerM2 / 1000) * 1000;
    $maxMad = round($surface * $highPerM2 / 1000) * 1000;
    if ($maxMad <= $minMad) {
        $maxMad = $minMad + 10000;
    }

    $nf = number_format($minMad, 0, ',', ' ');
    $xf = number_format($maxMad, 0, ',', ' ');

    $textFr = "Fourchette indicative : environ {$nf} à {$xf} MAD (hors imprévus, selon l’état réel des lieux et les finitions définitives). "
        . "Cette estimation automatique repose sur des ordres de grandeur courants à Agadir et la région ; elle ne remplace pas une visite et un devis détaillé.";

    $textAr = "تقدير تقريبي: حوالي {$nf} إلى {$xf} درهم (حسب حالة المكان والتشطيبات النهائية). "
        . "يعتمد هذا التقدير على معدلات شائعة في أكادير والجهة، ولا يغني عن زيارة ميدانية وتقدير تفصيلي مع الفريق.";

    $dFr = "Estimation indicative — ne constitue pas un devis contractuel. Un chargé DARNÉO validera votre projet sur place ou à distance.";
    $dAr = "تقدير استرشادي — لا يُعد عرض سعر تعاقدي. سيتم التحقق من مشروعكم مع فريق DARNÉO.";

    return [
        'min_mad' => (float) $minMad,
        'max_mad' => (float) $maxMad,
        'text_fr' => $textFr,
        'text_ar' => $textAr,
        'disclaimer_fr' => $dFr,
        'disclaimer_ar' => $dAr,
    ];
}

/**
 * @param list<string> $scopes
 * @return array{min_mad:float,max_mad:float,text:string,disclaimer:string}|null
 */
function darneo_openai_estimate(
    string $apiKey,
    string $model,
    float $surface,
    string $projectType,
    array $scopes,
    string $finish,
    string $city,
    string $notes,
    string $lang,
    array $heuristic
): ?array {
    $scopesStr = implode(', ', array_map('strval', $scopes));
    $hintMin = (int) $heuristic['min_mad'];
    $hintMax = (int) $heuristic['max_mad'];

    if ($lang === 'ar') {
        $system = "أنت مساعد لتقدير تكاليف التجديد في المغرب (جهة أكادير). أجب بـ JSON فقط بدون markdown. المفتاح: min_mad (رقم), max_mad (رقم), summary (نص عربي قصير), disclaimer (نص عربي قصير للإخلاء من المسؤولية). استخدم الدرهم المغربي. كن محافظاً وواقعياً.";
        $user = "المساحة: {$surface} م². نوع المشروع: {$projectType}. نطاق الأشغال: {$scopesStr}. مستوى التشطيب: {$finish}. المدينة: {$city}. ملاحظات: {$notes}. تقدير تقريبي آلي (مرجع): {$hintMin}-{$hintMax} درهم. اضبط النطاق إن لزم واشرح الافتراضات باختصار.";
    } else {
        $system = 'Tu es un assistant pour estimer des budgets de rénovation au Maroc (région d’Agadir). Réponds uniquement avec un JSON valide, sans markdown. Clés : min_mad (nombre), max_mad (nombre), summary (texte court en français), disclaimer (mention légale courte). Utilise le MAD. Reste prudent et réaliste.';
        $user = "Surface : {$surface} m². Type : {$projectType}. Lots : {$scopesStr}. Niveau de finition : {$finish}. Ville : {$city}. Notes : {$notes}. Fourchette heuristique de référence : {$hintMin}-{$hintMax} MAD. Ajuste si pertinent et cite les hypothèses brièvement.";
    }

    $payload = [
        'model' => $model,
        'messages' => [
            ['role' => 'system', 'content' => $system],
            ['role' => 'user', 'content' => $user],
        ],
        'temperature' => 0.35,
        'max_tokens' => 600,
    ];

    $ch = curl_init('https://api.openai.com/v1/chat/completions');
    curl_setopt_array($ch, [
        CURLOPT_POST => true,
        CURLOPT_HTTPHEADER => [
            'Content-Type: application/json',
            'Authorization: Bearer ' . $apiKey,
        ],
        CURLOPT_POSTFIELDS => json_encode($payload),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 45,
    ]);
    $res = curl_exec($ch);
    $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    if ($res === false || $code >= 400) {
        return null;
    }

    $json = json_decode($res, true);
    $content = $json['choices'][0]['message']['content'] ?? '';
    $content = trim($content);
    $content = preg_replace('/^```(?:json)?\s*/i', '', $content);
    $content = preg_replace('/\s*```$/', '', $content);

    $parsed = json_decode($content, true);
    if (!is_array($parsed) || !isset($parsed['min_mad'], $parsed['max_mad'])) {
        return null;
    }

    $min = (float) $parsed['min_mad'];
    $max = (float) $parsed['max_mad'];
    if ($min < 0 || $max < $min) {
        return null;
    }

    $summary = isset($parsed['summary']) ? (string) $parsed['summary'] : '';
    $disclaimer = isset($parsed['disclaimer']) ? (string) $parsed['disclaimer'] : '';

    return [
        'min_mad' => $min,
        'max_mad' => $max,
        'text' => $summary,
        'disclaimer' => $disclaimer,
    ];
}
