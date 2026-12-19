#!/usr/bin/env bash
# openclaw-patch.sh - Robust, idempotent patching for OpenClaw Arch Linux package
# (Optimized Version for Bun + Hardening)

set -euo pipefail

# This script handles all necessary transformations for a clean,
# reproducible build using Bun on Arch Linux.

PATCH_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$PATCH_DIR/openclaw"

echo "Applying optimized patches to OpenClaw in $REPO_ROOT (Idempotent)..."

cd "$REPO_ROOT"

# 1. Restore to pristine state (Idempotent)
echo "Restoring source tree to pristine state via git reset --hard..."
git reset --hard

# Create bunfig.toml to force Bun to always use hoisted linker
# and restrict to glibc linux-x64 only. This prevents musl-specific
# native packages (e.g. @anthropic-ai/*-linux-x64-musl, @github/*-linuxmusl-x64,
# sharp-linuxmusl-x64, lightningcss-linux-x64-musl, etc.) from ever being downloaded.
echo "Creating bunfig.toml..."
cat > bunfig.toml <<EOF
[install]
linker = "hoisted"

# Only glibc x64 Linux — prevents all the musl variants that cause
# "missing libc.musl-x86_64.so.1" errors in namcap/makepkg on Arch.
supportedArchitectures = { os = ["linux"], cpu = ["x64"], libc = ["glibc"] }
EOF

# 2. Patch package.json (Hoisting and pinning)
echo "Updating package.json and hoisting dependencies..."
node -e '
    const fs = require("fs");
    const pkg = JSON.parse(fs.readFileSync("package.json", "utf8"));

    // --- HOISTING ---
    // Runtime pins. The version already in root package.json wins.
    // These fallbacks are used only when that name is absent. They match
    // current main: unscoped baileys rc14, and the extensions/acpx agent
    // packages. axios, follow-redirects, and @hono/node-server stay
    // transitive (pnpm overrides, copied into bun overrides below).
    const hoistMap = {
        "node-edge-tts": "1.2.12",
        "playwright-core": "1.64.1",
        "grammy": "1.48.0",
        "baileys": "7.0.0-rc14",
        "@homebridge/ciao": "1.3.12",
        "@grammyjs/transformer-throttler": "1.2.1",
        "jimp": "1.6.1",
        "acpx": "0.26.0",
        "@agentclientprotocol/claude-agent-acp": "0.99.1",
        "@agentclientprotocol/codex-acp": "2.3.0",
        "undici": "8.14.1",
        "jsdom": "30.1.3",
        "zod": "4.6.7",
        "@openclaw/proxyline": "0.4.3",
        "@audio/decode": "4.4.0"
    };

    pkg.dependencies = pkg.dependencies || {};
    pkg.devDependencies = pkg.devDependencies || {};

    for (const [dep, ver] of Object.entries(hoistMap)) {
        // Prefer the version already declared upstream. Pinning older
        // fallbacks over current package.json (e.g. grammy/zod/proxyline)
        // causes tsdown type/API mismatches on current main.
        const existing = pkg.dependencies[dep] || pkg.devDependencies[dep];
        pkg.dependencies[dep] = existing || ver;
        if (pkg.devDependencies[dep]) {
            delete pkg.devDependencies[dep];
        }
    }

    // Build tools must track upstream. Pinning old tsdown/unrun breaks the
    // tsdown-build step (config API + --config-loader unrun peer). Hoist the
    // versions already declared in package.json into dependencies so bun
    // install still gets them under NODE_ENV=production / --production.
    const hoistUpstreamAsDeps = ["tsdown", "unrun", "tsx", "rolldown", "esbuild"];
    for (const dep of hoistUpstreamAsDeps) {
        const ver = pkg.devDependencies[dep] || pkg.dependencies[dep];
        if (ver) {
            pkg.dependencies[dep] = ver;
            delete pkg.devDependencies[dep];
        }
    }
    // Fallbacks if upstream ever drops the declaration from package.json.
    if (!pkg.dependencies.tsdown) pkg.dependencies.tsdown = "0.22.1";
    if (!pkg.dependencies.unrun) pkg.dependencies.unrun = "0.3.1";

    // --- BUN RESOLUTIONS ---
    if (pkg.pnpm && pkg.pnpm.overrides) {
        pkg.resolutions = Object.assign({}, pkg.resolutions || {}, pkg.pnpm.overrides);
        pkg.overrides = Object.assign({}, pkg.overrides || {}, pkg.pnpm.overrides);
    }
    // The deprecated audio-decode 3.12.0 alias must not be installed. Any
    // remaining request, including Baileys optional peer, resolves to
    // @audio/decode 4.4.0.
    const audioDecodeAlias = { "audio-decode": "npm:@audio/decode@4.4.0" };
    // Upstream is on OpenTelemetry 2.12.1 / sdk-node 0.223.2. That set is not
    // deprecated. Forcing 2.12.2 here disagrees with the sdk-node exact deps.
    const depFixes = Object.assign({}, audioDecodeAlias, {
        "rolldown-plugin-dts": "0.31.2"
    });
    pkg.resolutions = Object.assign({}, pkg.resolutions || {}, depFixes);
    pkg.overrides = Object.assign({}, pkg.overrides || {}, depFixes);

    // --- TRUSTED DEPENDENCIES ---
    // Bun only runs lifecycle scripts for packages listed here. rolldown and
    // esbuild ship native bindings that need postinstall; without them the
    // tsdown-build step can appear to "run" and produce no usable dist.
    const trusted = [
        "tsdown",
        "unrun",
        "rolldown",
        "esbuild",
        "@openclaw/fs-safe",
        "@discordjs/opus",
        "@google/genai",
        "@lydell/node-pty",
        "@matrix-org/matrix-sdk-crypto-nodejs",
        "@tloncorp/api",
        "@tloncorp/tlon-skill",
        "baileys",
        "@whiskeysockets/libsignal-node",
        "authenticate-pam",
        "node-llama-cpp",
        "protobufjs",
        "sharp"
    ];
    pkg.trustedDependencies = trusted; // Bun uses trustedDependencies or onlyBuiltDependencies
    if (pkg.pnpm) {
        pkg.pnpm.onlyBuiltDependencies = trusted;
    }

    // Ensure runtime workspace templates are included in published package files.
    // HEARTBEAT.md (the only template under src/) is required by the runtime
    // resolver in src/agents/workspace-templates.ts and workspace.ts.
    pkg.files = pkg.files || [];
    if (!pkg.files.includes("src/agents/templates/**")) {
        pkg.files.push("src/agents/templates/**");
    }

    fs.writeFileSync("package.json", JSON.stringify(pkg, null, 4));
'

# Do not rewrite the substring "pnpm" in package.json or scripts/. Current
# upstream names the runner scripts/pnpm-runner.mts and lists pnpm-workspace.yaml
# in package.json "files". A blanket substitution turns those into missing
# modules (bun-runner.mts) and breaks the tsdown build. build() sets
# OPENCLAW_BUILD_ALL_NO_PNPM=1, and scripts/build-all.mts already runs those
# steps with node instead of pnpm.

# Patch package.json workspaces for Bun (excluding root '.' to prevent issues)
echo "Configuring workspaces in package.json for Bun..."
node -e '
    const fs = require("fs");
    const pkg = JSON.parse(fs.readFileSync("package.json", "utf8"));
    pkg.workspaces = ["ui", "packages/*", "extensions/*"];
    fs.writeFileSync("package.json", JSON.stringify(pkg, null, 4));
'

# Replace workspace:* / file:* references to the root "openclaw" package with a
# depth-correct file: path. Required because we rewrite workspaces to exclude
# the root itself, and Bun refuses workspace: references to a non-member.
#
# Path depth matters:
#   ui/package.json              -> file:..      (one level below root)
#   packages/*/package.json      -> file:../..   (two levels)
#   extensions/*/package.json    -> file:../..   (two levels)
# A blanket file:../.. breaks ui (and any depth-1 package): Bun reports
#   Could not find package.json for "file:.." dependency "openclaw"
#   openclaw@file:../.. failed to resolve
echo "Rewriting openclaw workspace/file references to depth-correct file: paths..."
node -e '
    const fs = require("fs");
    const path = require("path");
    const root = process.cwd();

    function walk(dir, out = []) {
        for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
            if (ent.name === "node_modules" || ent.name === ".git") continue;
            const full = path.join(dir, ent.name);
            if (ent.isDirectory()) walk(full, out);
            else if (ent.name === "package.json") out.push(full);
        }
        return out;
    }

    const sections = ["dependencies", "devDependencies", "optionalDependencies", "peerDependencies"];
    let fixed = 0;
    for (const pkgPath of walk(root)) {
        if (path.resolve(pkgPath) === path.resolve(root, "package.json")) continue;
        let pkg;
        try { pkg = JSON.parse(fs.readFileSync(pkgPath, "utf8")); }
        catch { continue; }

        const relDir = path.relative(root, path.dirname(pkgPath));
        const depth = relDir ? relDir.split(path.sep).filter(Boolean).length : 0;
        if (depth < 1) continue;
        const fileRef = "file:" + Array(depth).fill("..").join("/");

        let changed = false;
        for (const section of sections) {
            const bag = pkg[section];
            if (!bag || typeof bag !== "object") continue;
            const ver = bag.openclaw;
            if (typeof ver !== "string") continue;
            // Only rewrite local/workspace refs (not semver ranges like ">=2026.7.2"
            // that live in peerDependenciesMeta-adjacent peerDependencies).
            if (ver.startsWith("workspace:") || ver.startsWith("file:") || ver.startsWith("link:")) {
                if (bag.openclaw !== fileRef) {
                    bag.openclaw = fileRef;
                    changed = true;
                }
            }
        }
        if (changed) {
            fs.writeFileSync(pkgPath, JSON.stringify(pkg, null, 2) + "\n");
            fixed++;
            console.log("  " + relDir + " -> openclaw: " + fileRef);
        }
    }
    console.log("Rewrote openclaw file: refs in " + fixed + " package.json file(s).");
'

# WhatsApp and the Baileys override pin the deprecated audio-decode name.
# The decoder API used by the waveform patch is the same on @audio/decode 4.4.0.
echo "Switching audio-decode pins to @audio/decode 4.4.0..."
node << 'EOF'
const fs = require("fs");
const path = require("path");

function walk(dir, out = []) {
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
        if (ent.name === "node_modules" || ent.name === ".git") continue;
        const full = path.join(dir, ent.name);
        if (ent.isDirectory()) walk(full, out);
        else if (ent.name === "package.json") out.push(full);
    }
    return out;
}

let changed = 0;
for (const pkgPath of walk(process.cwd())) {
    let pkg;
    try { pkg = JSON.parse(fs.readFileSync(pkgPath, "utf8")); }
    catch { continue; }
    const versionBumps = {
        "@opentelemetry/sdk-node": ["0.223.0", "0.223.2"],
        "@opentelemetry/api-logs": ["0.223.0", "0.223.2"],
        "@opentelemetry/sdk-logs": ["0.223.0", "0.223.2"],
        "@opentelemetry/configuration": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-logs-otlp-grpc": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-logs-otlp-http": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-logs-otlp-proto": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-metrics-otlp-grpc": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-metrics-otlp-http": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-metrics-otlp-proto": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-prometheus": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-trace-otlp-grpc": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-trace-otlp-http": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-trace-otlp-proto": ["0.223.0", "0.223.2"],
        "@opentelemetry/exporter-zipkin": ["2.12.0", "2.12.1"],
        "@opentelemetry/instrumentation": ["0.223.0", "0.223.2"],
        "@opentelemetry/otlp-exporter-base": ["0.223.0", "0.223.2"],
        "@opentelemetry/otlp-grpc-exporter-base": ["0.223.0", "0.223.2"],
        "@opentelemetry/context-async-hooks": ["2.12.0", "2.12.1"],
        "@opentelemetry/core": ["2.12.0", "2.12.1"],
        "@opentelemetry/propagator-b3": ["2.12.0", "2.12.1"],
        "@opentelemetry/propagator-jaeger": ["2.12.0", "2.12.1"],
        "@opentelemetry/resources": ["2.12.0", "2.12.1"],
        "@opentelemetry/sdk-metrics": ["2.12.0", "2.12.1"],
        "@opentelemetry/sdk-trace": ["2.12.0", "2.12.1"],
        "@opentelemetry/sdk-trace-base": ["2.12.0", "2.12.1"],
        "@opentelemetry/sdk-trace-node": ["2.12.0", "2.12.1"]
    };
    let touched = false;
    for (const section of ["dependencies", "devDependencies", "optionalDependencies", "peerDependencies"]) {
        const bag = pkg[section];
        if (!bag || typeof bag !== "object") continue;
        if (typeof bag["audio-decode"] === "string") {
            bag["@audio/decode"] = "4.4.0";
            delete bag["audio-decode"];
            touched = true;
        }
        for (const [name, [from, to]] of Object.entries(versionBumps)) {
            if (bag[name] === from) {
                bag[name] = to;
                touched = true;
            }
        }
    }
    if (!touched) continue;
    const text = JSON.stringify(pkg, null, 2) + "\n";
    fs.writeFileSync(pkgPath, text);
    changed++;
    console.log("  " + path.relative(process.cwd(), pkgPath));
}
console.log("Switched audio-decode in " + changed + " package.json file(s).");
EOF
python3 - << 'PY'
from pathlib import Path
path = Path("pnpm-workspace.yaml")
text = path.read_text()
replacements = {
    '"baileys>audio-decode": 3.12.0': '"baileys>@audio/decode": 4.4.0',
    # tsdown accepts ^0.28.8. 0.31.2 uses the unified yuku package and
    # oxc-resolver, so the split yuku-* packages and dts-resolver are not installed.
    '"tsdown>rolldown-plugin-dts": 0.28.8': '"tsdown>rolldown-plugin-dts": 0.31.2',
}
# 2.12.0 is the deprecated OpenTelemetry release. Current main already pins
# 2.12.1, which sdk-node 0.223.2 depends on. Either pin is acceptable.
otel_ok = ("2.12.0", "2.12.1", "2.12.2")
otel_keys = (
    '"@opentelemetry/core":',
    '"@opentelemetry/propagator-jaeger":',
)
missing = []
for old, new in replacements.items():
    if old in text:
        text = text.replace(old, new, 1)
    elif new not in text:
        missing.append(old)
for key in otel_keys:
    if any((key + " " + ver) in text for ver in otel_ok):
        if (key + " 2.12.0") in text:
            text = text.replace(key + " 2.12.0", key + " 2.12.1", 1)
    else:
        missing.append(key + " 2.12.0")
if missing:
    raise SystemExit("pnpm-workspace.yaml is missing: " + ", ".join(missing))
# These releases are newer than the 7-day minimumReleaseAge cutoff.
# Bun is already invoked with --minimum-release-age=0. pnpm still reads
# this list, and a strict miss aborts the UI install.
header = "minimumReleaseAgeExclude:\n"
excludes = [
    '  - "@opentelemetry/*"\n',
    '  - "rolldown-plugin-dts"\n',
    '  - "yuku"\n',
    '  - "@yuku-toolchain/*"\n',
]
if header not in text:
    raise SystemExit("pnpm-workspace.yaml has no minimumReleaseAgeExclude")
for line in excludes:
    if line not in text:
        text = text.replace(header, header + line, 1)
path.write_text(text)
PY

# Drop Bun/npm lockfiles so this install resolves the patched package.json.
# Keep pnpm-lock.yaml until bun install finishes: the prepare script hashes it
# while generating gateway protocol validators. The build does not use that
# lock (worker-deploy is disabled), so it is removed after install.
echo "Removing pre-existing Bun and npm lockfiles..."
rm -f bun.lock bun.lockb npm-shrinkwrap.json

# 4. Run bun install with hoisted linker to correctly flatten workspace dependencies.
# --minimum-release-age=0: upstream's 7-day cooldown (pnpm-workspace.yaml /
# .npmrc min-release-age) rejects packages this git snapshot intentionally
# depends on, including @openclaw/fs-safe. Arch -git builds track that tree.
bun install --linker hoisted --minimum-release-age=0
rm -f pnpm-lock.yaml

# Fail fast if the tsdown toolchain did not land. A broken .bin symlink with a
# missing package root is exactly what makes the tsdown-build step produce no dist.
if [[ ! -f node_modules/tsdown/dist/run.mjs ]]; then
    echo "error: bun install did not provide node_modules/tsdown/dist/run.mjs" >&2
    echo "error: package.json tsdown dep: $(node -pe 'require("./package.json").dependencies?.tsdown || require("./package.json").devDependencies?.tsdown || "MISSING"' 2>/dev/null || echo unknown)" >&2
    ls -la node_modules/.bin/tsdown node_modules/tsdown 2>&1 || true
    exit 1
fi
if [[ ! -d node_modules/unrun ]]; then
    echo "error: bun install did not provide node_modules/unrun (required by tsdown --config-loader unrun)" >&2
    exit 1
fi
echo "Verified tsdown toolchain: $(node -pe 'require("./node_modules/tsdown/package.json").version') + unrun $(node -pe 'require("./node_modules/unrun/package.json").version')"

# bun install does not apply pnpm patchedDependencies. rc14's recorded patch
# is what the WhatsApp plugin expects: @audio/decode channelData, Node HTTP
# uploads under Bun, and pipeline() for a body that ends early. The recorded
# file still names audio-decode; rewrite that hunk onto @audio/decode 4.4.0
# before applying it. @audio/decode returns { channelData, sampleRate }.
if [[ ! -d node_modules/baileys ]]; then
    echo "error: bun install did not provide node_modules/baileys" >&2
    exit 1
fi
if [[ ! -f patches/baileys@7.0.0-rc14.patch ]]; then
    echo "error: missing patches/baileys@7.0.0-rc14.patch" >&2
    exit 1
fi
baileys_ver="$(node -pe 'require("./node_modules/baileys/package.json").version')"
if [[ "$baileys_ver" != "7.0.0-rc14" ]]; then
    echo "error: node_modules/baileys is $baileys_ver, expected 7.0.0-rc14" >&2
    exit 1
fi
python3 - << 'PY'
from pathlib import Path
path = Path("patches/baileys@7.0.0-rc14.patch")
text = path.read_text()
old = """@@ -209,7 +209,7 @@ export async function getAudioWaveform(buffer, logger) {
             audioData = await toBuffer(buffer);
         }
         const audioBuffer = await decoder(audioData);
-        const rawData = audioBuffer.getChannelData(0); // We only need to work with one channel of data
+        const rawData = audioBuffer.channelData[0]; // We only need to work with one channel of data
         const samples = 64; // Number of samples we want to have in our final data set
         const blockSize = Math.floor(rawData.length / samples); // the number of samples in each subdivision
         const filteredData = [];
"""
new = """@@ -196,20 +196,20 @@ export async function getAudioWaveform(buffer, logger) {
 export async function getAudioWaveform(buffer, logger) {
     try {
         // @ts-ignore
-        const { default: decoder } = await import('audio-decode');
+        const { default: decoder } = await import('@audio/decode');
         let audioData;
         if (Buffer.isBuffer(buffer)) {
             audioData = buffer;
         }
         else if (typeof buffer === 'string') {
             const rStream = createReadStream(buffer);
             audioData = await toBuffer(rStream);
         }
         else {
             audioData = await toBuffer(buffer);
         }
         const audioBuffer = await decoder(audioData);
-        const rawData = audioBuffer.getChannelData(0); // We only need to work with one channel of data
+        const rawData = audioBuffer.channelData[0]; // We only need to work with one channel of data
         const samples = 64; // Number of samples we want to have in our final data set
         const blockSize = Math.floor(rawData.length / samples); // the number of samples in each subdivision
         const filteredData = [];
"""
if old in text:
    text = text.replace(old, new, 1)
elif "import('@audio/decode')" not in text:
    raise SystemExit("baileys patch is missing the waveform hunk")
old_peer = '+    "audio-decode": "^3.12.0",'
new_peer = '+    "@audio/decode": "^4.4.0",'
if old_peer in text:
    text = text.replace(old_peer, new_peer, 1)
elif new_peer not in text:
    raise SystemExit("baileys patch is missing the audio-decode peer hunk")
meta = """@@ -124,7 +124,7 @@
   "peerDependenciesMeta": {
-    "audio-decode": {
+    "@audio/decode": {
       "optional": true
     },
     "jimp": {
       "optional": true
     },
"""
if meta not in text:
    text = text.rstrip() + "\n" + meta
    if not text.endswith("\n"):
        text += "\n"
path.write_text(text)
PY
if ! grep -q 'channelData\[0\]' node_modules/baileys/lib/Utils/messages-media.js; then
    patch -d node_modules/baileys -p1 --forward --batch --fuzz=0 < patches/baileys@7.0.0-rc14.patch
fi
if ! grep -q "import('@audio/decode')" node_modules/baileys/lib/Utils/messages-media.js; then
    echo "error: baileys still imports audio-decode" >&2
    exit 1
fi
echo "Using patched baileys $baileys_ver"

# 5. Complex source patches
echo "Running complex source patches..."
node -e '
    const fs = require("fs");
    const path = require("path");

    // Scan plugins installed with bun into ~/.openclaw/node_modules.
    // Upstream discovers extensions/ and install records, not that node_modules
    // tree. utils.js no longer exports CONFIG_DIR; importing it fails tsdown.
    const discoveryPath = "src/plugins/discovery.ts";
    if (fs.existsSync(discoveryPath)) {
        let content = fs.readFileSync(discoveryPath, "utf8");
        const importLine = "import { resolveUserPath } from \"../utils.js\";";
        const anchor = [
            "        discoverInDirectory({",
            "          dir: roots.global,",
            "          origin: \"global\",",
            "          managedPluginDirs,",
            "          skipRootDirKeys: installedPluginDirKeys,",
            "        });",
        ].join("\n");
        if (content.includes("discoverNpmPluginsInConfigDir")) {
            console.log("plugin discovery patch already present");
        } else if (!content.includes(importLine) || !content.includes(anchor)) {
            console.log("discovery.ts layout changed; skipping ~/.openclaw/node_modules plugin scan patch");
        } else {
            content = content.replace(
                importLine,
                "import { resolveConfigDir } from \"../infra/config-dir.js\";\n" + importLine,
            );
            content = content.replace(
                anchor,
                anchor + "\n        discoverNpmPluginsInConfigDir(discoverInDirectory, env);",
            );
            content += `

function discoverNpmPluginsInConfigDir(
  discoverInDirectory: (params: { dir: string; origin: PluginOrigin }) => void,
  env: NodeJS.ProcessEnv,
) {
  const nodeModules = path.join(resolveConfigDir(env), "node_modules");
  if (!fs.existsSync(nodeModules)) return;
  let entries: fs.Dirent[];
  try {
    entries = fs.readdirSync(nodeModules, { withFileTypes: true });
  } catch {
    return;
  }
  for (const entry of entries) {
    if (!entry.isDirectory() || entry.name.startsWith(".")) continue;
    if (entry.name.startsWith("@")) {
      const scopeDir = path.join(nodeModules, entry.name);
      let scopeEntries: fs.Dirent[];
      try {
        scopeEntries = fs.readdirSync(scopeDir, { withFileTypes: true });
      } catch {
        continue;
      }
      for (const scopeEntry of scopeEntries) {
        if (!scopeEntry.isDirectory() || scopeEntry.name.startsWith(".")) continue;
        discoverInDirectory({
          dir: path.join(scopeDir, scopeEntry.name),
          origin: "global",
        });
      }
      continue;
    }
    discoverInDirectory({
      dir: path.join(nodeModules, entry.name),
      origin: "global",
    });
  }
}
`;
            fs.writeFileSync(discoveryPath, content);
            console.log("Patched plugin discovery to scan ~/.openclaw/node_modules");
        }
    }

    // Make HEARTBEAT template loading resilient: always use search dirs (src + docs fallback).
    // This ensures that even if packaging omitted src/agents/templates (pre-fix builds),
    // the docs/reference/templates copy can still be used as fallback.
    // The clean src version is still preferred when present.
    const workspaceTs = "src/agents/workspace.ts";
    if (fs.existsSync(workspaceTs)) {
        let content = fs.readFileSync(workspaceTs, "utf8");
        const before = "    const templateDirs =\n      name === DEFAULT_HEARTBEAT_FILENAME\n        ? [await resolveWorkspaceTemplateDir()]\n        : await resolveWorkspaceTemplateSearchDirs();";
        if (content.includes(before)) {
            const after = "    const templateDirs = await resolveWorkspaceTemplateSearchDirs();";
            content = content.replace(before, after);
            fs.writeFileSync(workspaceTs, content);
        }
    }
'

# scripts/pnpm-runner.mts is the current runner. build-all.mts does not use it
# when OPENCLAW_BUILD_ALL_NO_PNPM=1. Do not overwrite it, and do not replace
# extensions/canvas/scripts/pnpm-runner.mjs — that file is a separate module
# with its own exports.

# 8. Fix Proxyline ESM resolution
echo "Fixing @openclaw/proxyline ESM exports..."
node -e '
    const fs = require("fs");
    const path = "node_modules/@openclaw/proxyline/package.json";
    if (fs.existsSync(path)) {
        const pkg = JSON.parse(fs.readFileSync(path, "utf8"));
        pkg.exports = {
            ".": "./dist/index.js",
            "./dispatcher-brand": "./dist/dispatcher-brand.js"
        };
        fs.writeFileSync(path, JSON.stringify(pkg, null, 4));
    }
'

# 7. Fix extension specific errors
sed -i 's/typeof import("@discordjs\/opus")/any/g' extensions/discord/src/voice/sdk-runtime.ts 2>/dev/null || true
sed -i 's/abortWith(requestSignal)/abortWith(requestSignal as any)/g' extensions/telegram/src/bot.ts 2>/dev/null || true

# Fix duplicate import in googlechat (causes PARSE_ERROR in rolldown)
sed -i '/resolveGoogleChatAccount,/{n; /listGoogleChatAccountIds,/d}' extensions/googlechat/src/channel.ts 2>/dev/null || true

echo "All optimized patches applied successfully."
