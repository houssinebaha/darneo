#!/usr/bin/env node
/**
 * Fetch a Stitch screen from a stitch.withgoogle.com project URL.
 * Auth (voir https://github.com/google-labs-code/stitch-sdk ) :
 *   - STITCH_API_KEY (header X-Goog-Api-Key), ou
 *   - STITCH_ACCESS_TOKEN + GOOGLE_CLOUD_PROJECT (OAuth / compte GCP)
 *
 * Usage:
 *   STITCH_API_KEY=... node scripts/fetch-stitch-from-url.mjs "https://stitch.withgoogle.com/projects/7310475620086261120?node-id=2a930f7b222e492386d8cc6e14dc20ff"
 *
 * Writes HTML to darneo-stitch-frontend/stitch-import/screen.html
 */

import { mkdir, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = join(__dirname, "..");
const OUT_DIR = join(ROOT, "darneo-stitch-frontend", "stitch-import");

function parseStitchUrl(raw) {
  const u = new URL(raw);
  const m = u.pathname.match(/\/projects\/(\d+)/);
  if (!m) throw new Error("Could not parse project id from URL path");
  const projectId = m[1];
  const nodeId = u.searchParams.get("node-id");
  if (!nodeId) throw new Error("Missing node-id query param (screen id)");
  return { projectId, screenId: nodeId };
}

async function main() {
  const url = process.argv[2];
  if (!url) {
    console.error(
      "Usage: node scripts/fetch-stitch-from-url.mjs <stitch.withgoogle.com URL>"
    );
    process.exit(1);
  }
  const hasKey = Boolean(process.env.STITCH_API_KEY);
  const hasOAuth =
    Boolean(process.env.STITCH_ACCESS_TOKEN) &&
    Boolean(process.env.GOOGLE_CLOUD_PROJECT);
  if (!hasKey && !hasOAuth) {
    console.error(
      "Set STITCH_API_KEY, or STITCH_ACCESS_TOKEN + GOOGLE_CLOUD_PROJECT (see .env.example)."
    );
    process.exit(1);
  }

  const { projectId, screenId } = parseStitchUrl(url);
  console.log("Project:", projectId, "Screen:", screenId);

  const { Stitch, StitchToolClient, stitch } = await import(
    "@google/stitch-sdk"
  );
  const sdk =
    hasOAuth && !hasKey
      ? new Stitch(
          new StitchToolClient({
            accessToken: process.env.STITCH_ACCESS_TOKEN,
            projectId: process.env.GOOGLE_CLOUD_PROJECT,
          })
        )
      : stitch;
  const project = sdk.project(projectId);
  const screen = await project.getScreen(screenId);
  const htmlUrl = await screen.getHtml();
  if (!htmlUrl || typeof htmlUrl !== "string") {
    console.error("No HTML URL returned from Stitch.", screen);
    process.exit(1);
  }

  const res = await fetch(htmlUrl);
  if (!res.ok) {
    console.error("Download failed:", res.status, res.statusText);
    process.exit(1);
  }
  const html = await res.text();
  await mkdir(OUT_DIR, { recursive: true });
  const outFile = join(OUT_DIR, "screen.html");
  await writeFile(outFile, html, "utf8");
  console.log("Wrote", outFile, `(${html.length} bytes)`);

  try {
    const imgUrl = await screen.getImage();
    if (imgUrl && typeof imgUrl === "string") {
      const imgRes = await fetch(imgUrl);
      if (imgRes.ok) {
        const buf = Buffer.from(await imgRes.arrayBuffer());
        const shot = join(OUT_DIR, "screen.png");
        await writeFile(shot, buf);
        console.log("Wrote", shot);
      }
    }
  } catch (_) {
    /* optional */
  }
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
