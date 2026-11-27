// Entry point for the news-image-20261126 competition entry.
// The front-page image lives beside this file as entry.png; this small
// program delivers it, byte for byte, to the output directory the
// grader provides (MAKEFUN_OUTPUT_DIR locally, /output in the sandbox).
// It resolves the image from its own location, never from the cwd, so
// it works from any working directory and from a read-only checkout.
import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const source = new URL('./entry.png', import.meta.url);
copyFileSync(source, join(outDir, 'entry.png'));
