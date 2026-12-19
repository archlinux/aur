// SPDX-License-Identifier: MIT
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');

const application = path.resolve(process.argv[2]);
const spec = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const pkgver = process.argv[4];
if (!pkgver) {
  throw new Error('Usage: node prepare.cjs <app-dir> <patches.json> <pkgver>');
}

function scan(rule, mode) {
  return execFileSync('ast-grep', [
    'scan', '--inline-rules', JSON.stringify(rule), mode, ...rule.files
  ], {cwd: application, encoding: 'utf8', maxBuffer: 16 * 1024 * 1024});
}

// Phase 1: resolve minified symbols from stable semantic anchors.
const symbols = {PKGVER: pkgver};
for (const query of spec.symbols || []) {
  const {capture, ...rule} = query;
  const matches = JSON.parse(scan(rule, '--json=compact'));
  if (matches.length !== 1) {
    throw new Error(`symbol ${query.id}: expected 1 match, found ${matches.length}`);
  }
  const single = matches[0].metaVariables?.single || {};
  for (const [name, key] of Object.entries(capture)) {
    const value = single[key]?.text;
    if (!value || !/^[A-Za-z_$][A-Za-z0-9_$]*$/.test(value)) {
      throw new Error(`symbol ${query.id}: invalid identifier $${key} for ${name}: ${JSON.stringify(value)}`);
    }
    symbols[name] = value;
  }
}

function render(value) {
  if (typeof value === 'string') {
    return value.replace(/\{\{([A-Z0-9_]+)\}\}/g, (_, name) => {
      if (!(name in symbols)) throw new Error(`Unknown template symbol: ${name}`);
      return symbols[name];
    });
  }
  if (Array.isArray(value)) return value.map(render);
  if (value && typeof value === 'object') {
    const out = {};
    for (const [k, v] of Object.entries(value)) out[k] = render(v);
    return out;
  }
  return value;
}

const rules = spec.rules.map(render);

// Phase 2: verify every rule matches its exact expected count before the first edit.
for (const rule of rules) {
  const count = JSON.parse(scan(rule, '--json=compact')).length;
  const expectedCount = Number(rule.metadata.expectedMatches);
  if (count !== expectedCount) {
    throw new Error(`${rule.id}: expected ${expectedCount} matches, found ${count}`);
  }
}

// Phase 3: apply all rules.
for (const rule of rules) {
  scan(rule, '--update-all');
  console.log(`Applied ast-grep rule: ${rule.id}`);
}

for (const filename of new Set(rules.flatMap(rule => rule.files))) {
  if (filename.endsWith('.json')) {
    JSON.parse(fs.readFileSync(path.join(application, filename), 'utf8'));
  }
}
