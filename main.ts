// main.ts — entrypoint for news-image-20261125 (Node 22, stdlib only).
//
// What it does: copy the front-page image this repository already holds
// (entry.png, drawn at build time by draw.py) into the grader's output
// folder. Nothing is generated here and nothing is fetched: the program
// reads one committed file and writes it once.
//
// Why copy-only: the grader runs this file as user 65534 with the repo
// mounted read-only, so any attempt to redraw the picture in place would
// fail on a write. draw.py is a local build tool and never runs here.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const committedImage = join(repoRoot, "entry.png");
const outputFolder = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outputFolder, "entry.png");
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47];
const ONE_MIB = 1024 * 1024;

mkdirSync(outputFolder, { recursive: true });

const imageBytes = readFileSync(committedImage);
const looksLikePng = PNG_SIGNATURE.every(
  (byte, index) => imageBytes[index] === byte,
);
if (imageBytes.length < PNG_SIGNATURE.length || !looksLikePng) {
  throw new Error("entry.png does not start with a PNG signature");
}
if (imageBytes.length > ONE_MIB) {
  throw new Error(
    `entry.png is ${imageBytes.length} bytes, over the 1 MiB limit`,
  );
}

copyFileSync(committedImage, destination);
const digest = createHash("sha256").update(imageBytes).digest("hex");
console.log(`copied entry.png (${imageBytes.length} bytes, sha256 ${digest})`);
console.log(`destination: ${destination}`);
