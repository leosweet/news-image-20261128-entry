// main.ts — news-image-20261128 v2 entrypoint.
// Writes the pre-rendered 1024x1024 infographic (entry.png, drawn by
// render.py from the full day of Saturday 28 November 2026 news) to the
// grader's output directory. Node 22 standard library only; no network.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const dest = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(dest, { recursive: true });
copyFileSync(join(here, "entry.png"), join(dest, "entry.png"));
console.log("entry.png copied to", dest);
