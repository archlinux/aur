import { readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const [patcher, file] = process.argv.slice(2);
const { patchPhoenixHost } = await import(pathToFileURL(join(patcher, "src/lib/apk/native.ts")));

const bytes = await readFile(file);
const { offset, length } = patchPhoenixHost(bytes, "x86_64");
await writeFile(file, bytes);
console.log(`patched ${file} at 0x${offset.toString(16)} (${length} bytes)`);
