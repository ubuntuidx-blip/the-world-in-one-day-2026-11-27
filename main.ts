// The World in One Day — the news of Friday 27 November 2026 in one image (Node 22).
// The image beside this file, entry.png, was drawn for this entry by draw.py (in this
// repository): a broadsheet front page in miniature, six illustrated panels covering the
// day's lead stories, all first reported on 27 November 2026. This program hands it in:
// it copies entry.png to /output/entry.png. Outside the grader, MAKEFUN_OUTPUT_DIR
// stands in for /output:  MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(out, { recursive: true });
copyFileSync(join(here, 'entry.png'), join(out, 'entry.png'));
process.stdout.write(`news-image: wrote entry.png into ${out}\n`);
