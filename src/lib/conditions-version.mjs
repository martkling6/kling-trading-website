import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

// Wix's CDN can retain an outdated response at the unchanged JSON path.
export function versionedConditionsUrl(path) {
  const version = createHash('sha256').update(readFileSync('public' + path)).digest('hex').slice(0, 16);
  return path + '?v=' + version;
}
