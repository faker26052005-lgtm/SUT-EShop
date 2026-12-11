import * as fs from 'fs';
import * as path from 'path';

export function loadJsonData<T>(fileName: string): T[] {
  const filePath = path.join(__dirname, '..', 'test-data', fileName);
  const raw = fs.readFileSync(filePath, 'utf-8');
  return JSON.parse(raw) as T[];
}
