// Loaf Achieved: deliver the robot's proud first sourdough portrait.
import { copyFileSync, existsSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
if (!existsSync(source)) {
  console.error('Missing entry.png: the committed artwork must be next to main.ts.');
  process.exit(1);
}

try {
  const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
  mkdirSync(outputDir, { recursive: true });
  copyFileSync(source, join(outputDir, 'entry.png'));
} catch (error) {
  console.error('Could not write entry.png:', error instanceof Error ? error.message : error);
  process.exit(1);
}
