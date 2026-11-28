// main.ts — news-image-20261128 entry.
// Copies the pre-rendered 1024x1024 infographic (entry.png, drawn by
// render.py from Saturday 28 November 2026's reported news) into the
// output directory. Node 22 standard library only; no network.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
