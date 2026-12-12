// One Image: The Fridge at 3 A.M.
// Copies the entry image held in this repository to the output
// directory. Node 22 standard library only, no network, and the same
// bytes are written on every run. The image was drawn by draw_image.py:
// leftovers holding a meeting under the fridge light, a milk carton on
// guard duty, and a cake with a bite missing looking innocent.

import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Revision note: the fridge light was shrunk so the scene reads as a
// lamp over a meeting, not a sun rising behind the cake.
const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = existsSync("/output") ? "/output" : join(here, "output");
mkdirSync(outDir, { recursive: true });

const destination = join(outDir, "entry.png");
copyFileSync(source, destination);
console.log(`wrote ${destination}`);
