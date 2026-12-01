// Entry program for the Cutest Dog Picture Showdown bounty.
//
// Validates the committed entry.png (PNG signature, size <= 1 MiB,
// dimensions <= 1024x1024) using only the Node standard library, then
// copies it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024; // 1 MiB
const MAX_DIMENSION = 1024;

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, "entry.png");

  const stat = statSync(source);
  if (stat.size > MAX_BYTES) {
    fail(`entry.png is ${stat.size} bytes, over the 1 MiB limit`);
  }

  const bytes = readFileSync(source);
  const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  for (let i = 0; i < signature.length; i++) {
    if (bytes[i] !== signature[i]) fail("entry.png is not a PNG file");
  }

  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    fail("entry.png is missing its IHDR chunk");
  }

  // IHDR chunk: width and height are big-endian uint32 at offsets 16 and 20.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_DIMENSION || height > MAX_DIMENSION) {
    fail(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
  }

  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  copyFileSync(source, target);
  console.log(`ok: wrote ${target} (${width}x${height}, ${stat.size} bytes)`);
}

main();
