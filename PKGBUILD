# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

pkgname=stably-orca
pkgver=1.4.319
pkgrel=1
pkgdesc='Stably AI Orca agentic coding IDE and headless runtime (built from source)'
arch=('x86_64' 'aarch64')
url='https://github.com/stablyai/orca'
license=('MIT')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'dbus'
  'electron45'
  'gcc-libs'
  'gdk-pixbuf2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libdrm'
  'libnotify'
  'libsecret'
  'libxcomposite'
  'libxdamage'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'libxss'
  'libxtst'
  'mesa'
  'nss'
  'python'
  'python-gobject'
  'systemd-libs'
  'wayland'
  'vulkan-icd-loader'
  'zlib'
)
optdepends=(
  'kwin: optional KWin virtual Wayland compositor service'
  'wl-clipboard: Wayland clipboard support for computer-use'
  'xclip: X11 clipboard support for computer-use'
  'xsel: alternative X11 clipboard support for computer-use'
  'xdotool: X11 hotkey and window activation support for computer-use'
  'xorg-server-xvfb: automatic virtual X display when no DISPLAY is provided'
  'xorg-xauth: Xwayland authentication for the KWin virtual display service'
  'xorg-xdpyinfo: external X display readiness validation'
  'xorg-xwayland: Xwayland support for the KWin virtual display service'
)
makedepends=(
  'nodejs-lts-krypton'
  'python-setuptools'
  'rust'
)
provides=("orca-ide=$pkgver")
conflicts=('stably-orca-bin' 'stably-orca-git' 'orca-ide' 'orca-ide-bin')
options=('!strip' '!debug')
install=stably-orca.install

_pnpmver=12.18.0
_bunver=1.5.0
_bunrevision=1.5.0+9749a871a
_electronmajor=45
# GitHub tag archives are mutable: a retag keeps the same URL and silently
# changes the payload, so pin the peeled commit of tag v$pkgver instead.
# Version bumps must resolve `git ls-remote $url "refs/tags/v<ver>^{}"` and
# update _commit together with pkgver and the source checksum.
_commit=1039097d43420466f3316995617c5ae525066317
source=(
  "$pkgname-$pkgver-$_commit.tar.gz::$url/archive/$_commit.tar.gz"
  "pnpm-$_pnpmver.tgz::https://registry.npmjs.org/pnpm/-/pnpm-$_pnpmver.tgz"
  'stably-orca.sh'
  'orca-ide.sh'
  'stably-orca.desktop'
  'stably-orca-serve@.service'
  'stably-orca-serve-systemd'
  'stably-orca-kwin-virtual@.service'
  'stably-orca-kwin-display'
  'stably-orca-serve.env.example'
  'stably-orca-serve-kwin.conf.example'
)
source_x86_64=(
  "pnpm-exe-linux-x64-$_pnpmver.tgz::https://registry.npmjs.org/@pnpm/exe.linux-x64/-/exe.linux-x64-$_pnpmver.tgz"
  "bun-linux-x64-$_bunver.tgz::https://registry.npmjs.org/@oven/bun-linux-x64/-/bun-linux-x64-$_bunver.tgz"
)
source_aarch64=(
  "pnpm-exe-linux-arm64-$_pnpmver.tgz::https://registry.npmjs.org/@pnpm/exe.linux-arm64/-/exe.linux-arm64-$_pnpmver.tgz"
  "bun-linux-aarch64-$_bunver.tgz::https://registry.npmjs.org/@oven/bun-linux-aarch64/-/bun-linux-aarch64-$_bunver.tgz"
)
sha256sums=('f1895cb7d74b2d3d52aa7c90848672b4fd088d709ee79f8a9fbc76ed6cf60e62'
  '29d1d7d99bf6ec6d0a3dbb0ec5656f0d16e997e8be676ca45c581d11cb71f753'
  '44631efb6f8fbe5356304c93437c33d008dd94653222732234ad41efb23c52a4'
  '408f13e3c31e84cd268be94241954e25ca06d6fafa1fe563d06f68485ca5b281'
  '77a10524dc1b971fecd99a5be47b13f93021b0882495ed32a37d12a2f7fed835'
  '0d262438d6ca1de562db33ba8373ccc08298f3fdfa18209864d4189bddfaf742'
  'd423881ade5704432cbe9afea626438991a1dcda3dda3ed18811e1b3fd721e1e'
  '3b1943f5b65997ce52196f055b3c10b30dd5e81ae934a91bff096d42c7fcc425'
  'aba5146aed46aa61abf4000285460f088698f618991d81ef9730d408173cc253'
  'c97fe80d1e55c274207f62c6b388ae4573627028624ae73bcabd0eabcc7d76e5'
  'eacec99a44af83ed452e367f343e69042a21f8d9750f15a6447b7de2991146a0'
)
sha256sums_x86_64=('679df2eedf158f639db6d1f00e713d766d0d7afc6a931bc51497a625d1e1bdf7'
  'ad27ca7de655a39872dbc6827bb41cd1bdc321eeeacb6d84861d28908784f7b6'
)
sha256sums_aarch64=('2e326930b9b670712df1c93849d725c85f6b897cdf9239ee724b587c50ddd5bc'
  'ede5afe3192cab3d7cfcb808735136e214ee831e062695aeabec5c056aed9a28'
)
noextract=(
  "pnpm-$_pnpmver.tgz"
  "pnpm-exe-linux-x64-$_pnpmver.tgz"
  "pnpm-exe-linux-arm64-$_pnpmver.tgz"
  "bun-linux-x64-$_bunver.tgz"
  "bun-linux-aarch64-$_bunver.tgz"
)

prepare() {
  local pnpm_platform bun_platform
  case $CARCH in
    x86_64) pnpm_platform=linux-x64; bun_platform=linux-x64 ;;
    aarch64) pnpm_platform=linux-arm64; bun_platform=linux-aarch64 ;;
    *)
      printf 'ERROR: unsupported pnpm platform for architecture %s\n' "$CARCH" >&2
      return 1
      ;;
  esac

  rm -rf "$srcdir/pnpm"
  install -d "$srcdir/pnpm"
  bsdtar -xf "$srcdir/pnpm-$_pnpmver.tgz" --strip-components 1 -C "$srcdir/pnpm"

  local pnpm_exe="$srcdir/pnpm/node_modules/@pnpm/exe.$pnpm_platform"
  install -d "$pnpm_exe"
  bsdtar -xf "$srcdir/pnpm-exe-$pnpm_platform-$_pnpmver.tgz" \
    --strip-components 1 -C "$pnpm_exe"
  node "$srcdir/pnpm/install.js"

  local pnpm_version
  pnpm_version=$("$srcdir/pnpm/pnpm" --version)
  if [[ $pnpm_version != "$_pnpmver" ]]; then
    printf 'ERROR: expected pnpm %s, found %s\n' \
      "$_pnpmver" "$pnpm_version" >&2
    return 1
  fi

  install -d "$srcdir/bun"
  bsdtar -xf "$srcdir/bun-$bun_platform-$_bunver.tgz" \
    --strip-components 2 -C "$srcdir/bun" package/bin/bun
  local bun_revision
  bun_revision=$("$srcdir/bun/bun" --revision)
  if [[ $bun_revision != "$_bunrevision" ]]; then
    printf 'ERROR: expected Bun %s, found %s\n' "$_bunrevision" "$bun_revision" >&2
    return 1
  fi

  cd "$srcdir/orca-$_commit"
  ORCA_COMMIT="$_commit" python - <<'PY'
import os
from pathlib import Path
# Keep the plain-Node usage/error checks on slow builders, including emulation.
# Only the build-time deadline changes; hung entries still fail closed.
vite_config = Path("electron.vite.config.ts")
vite_data = vite_config.read_text()
guard_call = "createPlainNodeEntryGuardPlugin(),"
if vite_data.count(guard_call) != 1:
    raise SystemExit("unexpected plain-Node entry guard config shape")
vite_config.write_text(vite_data.replace(
    guard_call,
    "createPlainNodeEntryGuardPlugin({ timeoutMs: 120_000, killGraceMs: 2_000 }),",
))

path = Path("config/electron-builder.config.cjs")
data = path.read_text()

replacements = [
    (
        "const {\n"
        "  verifyLinuxGlibcFloor\n"
        "} = require('./scripts/native-build/linux/verify-linux-glibc-floor.cjs')\n",
        "",
    ),
    (
        "const {\n"
        "  ensureBundledWaylandClipboard,\n"
        "  finalizePackagedWaylandClipboard\n"
        "} = require('./wayland-clipboard-resources.cjs')\n",
        "const { finalizePackagedWaylandClipboard } = "
        "require('./wayland-clipboard-resources.cjs')\n",
    ),
    (
        "const {\n"
        "  ensureBundledProviderExec,\n"
        "  finalizePackagedProviderExec\n"
        "} = require('./provider-exec-resources.cjs')\n",
        "const { finalizePackagedProviderExec } = "
        "require('./provider-exec-resources.cjs')\n",
    ),
    (
        "const {\n"
        "  appImageNodeRuntimeFpmArgs,\n"
        "  placeAppImageNodeRuntime,\n"
        "  verifyAppImageNodeRuntimeServesPty\n"
        "} = require('./scripts/desktop-distribution/linux/appimage-node-runtime.cjs')\n",
        "const { appImageNodeRuntimeFpmArgs } = "
        "require('./scripts/desktop-distribution/linux/appimage-node-runtime.cjs')\n",
    ),
    (
        "    return Promise.all([\n"
        "      import('./scripts/native-build/build-journal-file-lock.mjs').then(\n"
        "        ({ buildJournalFileLock }) => {\n"
        "          const lockName =\n"
        "            context.electronPlatformName === 'win32' ? 'journal-file-lock.exe' : 'journal-file-lock'\n"
        "          const arch = normalizeElectronArchitecture(context.arch)\n"
        "          buildJournalFileLock(\n"
        "            join(__dirname, '..', journalFileLockBuildDir, arch, lockName),\n"
        "            arch,\n"
        "            {\n"
        "              glibcFloor: context.electronPlatformName === 'linux' ? 'desktop' : false\n"
        "            }\n"
        "          )\n"
        "        }\n"
        "      ),\n"
        "      ...(context.electronPlatformName !== 'win32'\n"
        "        ? [\n"
        "            import('./scripts/native-build/build-worktree-cow-clone.mjs').then(\n"
        "              ({ buildWorktreeCowClone }) => {\n"
        "                const arch = normalizeElectronArchitecture(context.arch)\n"
        "                buildWorktreeCowClone(\n"
        "                  join(__dirname, '..', worktreeCowCloneBuildDir, arch, 'orca-worktree-cow-clone'),\n"
        "                  arch,\n"
        "                  {\n"
        "                    glibcFloor: context.electronPlatformName === 'linux' ? 'desktop' : false\n"
        "                  }\n"
        "                )\n"
        "              }\n"
        "            )\n"
        "          ]\n"
        "        : []),\n"
        "      import('./scripts/native-build/build-orca-sidecar.mjs').then(({ buildOrcaSidecar }) => {\n"
        "        const sidecarName =\n"
        "          context.electronPlatformName === 'win32' ? 'orca-sidecar.exe' : 'orca-sidecar'\n"
        "        const arch = normalizeElectronArchitecture(context.arch)\n"
        "        buildOrcaSidecar(\n"
        "          join(\n"
        "            __dirname,\n"
        "            '..',\n"
        "            orcaSidecarBuildDir,\n"
        "            `${context.electronPlatformName}-${arch}`,\n"
        "            sidecarName\n"
        "          ),\n"
        "          arch,\n"
        "          {\n"
        "            platform: context.electronPlatformName,\n"
        "            optional: true\n"
        "          }\n"
        "        )\n"
        "      }),\n"
        "      import('./scripts/native-build/build-orca-terminal-host.mjs').then(\n"
        "        ({ buildOrcaTerminalHost }) => {\n"
        "          const binName =\n"
        "            context.electronPlatformName === 'win32'\n"
        "              ? 'orca-terminal-host.exe'\n"
        "              : 'orca-terminal-host'\n"
        "          const arch = normalizeElectronArchitecture(context.arch)\n"
        "          buildOrcaTerminalHost(\n"
        "            join(\n"
        "              __dirname,\n"
        "              '..',\n"
        "              orcaTerminalHostBuildDir,\n"
        "              `${context.electronPlatformName}-${arch}`,\n"
        "              binName\n"
        "            ),\n"
        "            arch,\n"
        "            {\n"
        "              platform: context.electronPlatformName,\n"
        "              optional: false\n"
        "            }\n"
        "          )\n"
        "        }\n"
        "      )\n"
        "    ])\n",
        "",
    ),
    (
        "  beforePack: (\n"
        "    context,\n"
        "    mobileWebBundleDir = MOBILE_WEB_BUNDLE_DIR,\n"
        "    ensureWaylandClipboard = ensureBundledWaylandClipboard,\n"
        "    orcadTemplateDir = join(__dirname, '..', orcadTemplateExtraResource.from),\n"
        "    ensureProviderExec = ensureBundledProviderExec\n"
        "  ) => {",
        "  beforePack: (\n"
        "    context,\n"
        "    mobileWebBundleDir = MOBILE_WEB_BUNDLE_DIR,\n"
        "    orcadTemplateDir = join(__dirname, '..', orcadTemplateExtraResource.from)\n"
        "  ) => {",
    ),
    (
        "    if (context.electronPlatformName === 'linux') {\n"
        "      ensureWaylandClipboard(context.arch)\n"
        "    }\n",
        "",
    ),
    (
        "    if (context.electronPlatformName !== 'win32') {\n"
        "      ensureProviderExec(context.electronPlatformName, context.arch)\n"
        "    }\n",
        "",
    ),
]
for old, new in replacements:
    if data.count(old) != 1:
        raise SystemExit(f"unexpected electron-builder config shape: {old[:60]!r}")
    data = data.replace(old, new)

start = "    let appImageNodeRuntime = null\n"
end = "    verifyPackagedMainRuntimeDeps(resourcesDir)\n"
if data.count(start) != 1 or data.count(end) != 1:
    raise SystemExit("unexpected Linux runtime hook shape")
start_index = data.index(start)
end_index = data.index(end, start_index)
after_pack_linux = (
    "    if (context.electronPlatformName === 'linux') {\n"
    "      finalizePackagedWaylandClipboard(resourcesDir)\n"
    "      finalizePackagedProviderExec(resourcesDir, 'linux')\n"
    "    }\n"
)
data = data[:start_index] + after_pack_linux + data[end_index:]

runtime_probe = (
    "      if (appImageNodeRuntime) {\n"
    "        await verifyAppImageNodeRuntimeServesPty(resourcesDir, appImageNodeRuntime)\n"
    "      }\n"
)
if data.count(runtime_probe) != 1:
    raise SystemExit("unexpected AppImage runtime probe shape")
data = data.replace(runtime_probe, "")

path.write_text(data)

commit_path = Path("config/scripts/build-identity/build-source-commit.mjs")
if not commit_path.is_file():
    raise SystemExit("missing config/scripts/build-identity/build-source-commit.mjs")
commit_path.write_text(
    "export function resolveBuildSourceCommit() {\n"
    f"  return '{os.environ['ORCA_COMMIT']}'\n"
    "}\n"
)
PY
}

build() {
  cd "$srcdir/orca-$_commit"

  local electron_dist="/usr/lib/electron$_electronmajor"
  local electron_version
  electron_version=$(<"$electron_dist/version")
  electron_version=${electron_version#v}
  if [[ $electron_version != "$_electronmajor".* ]]; then
    printf 'ERROR: electron%s provides unexpected version %s\n' \
      "$_electronmajor" "$electron_version" >&2
    return 1
  fi

  local wayland_arch
  case $CARCH in
    x86_64) wayland_arch=x64 ;;
    aarch64) wayland_arch=arm64 ;;
    *)
      printf 'ERROR: unsupported Wayland clipboard architecture %s\n' "$CARCH" >&2
      return 1
      ;;
  esac
  local wayland_out="native/wayland-clipboard/.build/$wayland_arch"
  install -d "$wayland_out"
  gcc \
    -O2 -Wall -Wextra -Werror \
    -fstack-protector-strong -D_FORTIFY_SOURCE=2 \
    -fPIE -pie -Wl,-z,relro,-z,now \
    native/wayland-clipboard/wayland-clipboard.c \
    native/wayland-clipboard/x11-clipboard-publisher.c \
    -ldl \
    -o "$wayland_out/orca-wayland-clipboard"
  local journal_arch
  case $CARCH in
    x86_64) journal_arch=x64 ;;
    aarch64) journal_arch=arm64 ;;
    *)
      printf 'ERROR: unsupported journal file lock architecture %s\n' "$CARCH" >&2
      return 1
      ;;
  esac
  local journal_out="native/journal-file-lock/.build/$journal_arch"
  install -d "$journal_out"
  gcc \
    -O2 -Wall -Wextra -Werror \
    -fstack-protector-strong -D_FORTIFY_SOURCE=2 \
    -fPIE -pie -Wl,-z,relro,-z,now \
    native/journal-file-lock/main.c \
    -o "$journal_out/journal-file-lock"
  local cow_clone_out="native/worktree-cow-clone/.build/$journal_arch"
  install -d "$cow_clone_out"
  gcc \
    -O2 -std=c11 -Wall -Wextra -Werror -pthread \
    -fstack-protector-strong -D_FORTIFY_SOURCE=2 \
    -fPIE -pie -Wl,-z,relro,-z,now \
    native/worktree-cow-clone/main.c \
    -o "$cow_clone_out/orca-worktree-cow-clone"


  local pnpm=("$srcdir/pnpm/pnpm")

  export HOME="$srcdir/.home"
  export XDG_CACHE_HOME="$srcdir/.cache"
  export XDG_DATA_HOME="$srcdir/.local/share"
  export PNPM_HOME="$srcdir/.pnpm-home"
  export npm_config_cache="$srcdir/.npm"
  export npm_config_manage_package_manager_versions=false
  export npm_config_store_dir="$srcdir/.pnpm-store"
  export ELECTRON_BUILDER_CACHE="$srcdir/.cache/electron-builder"
  export ELECTRON_OVERRIDE_DIST_PATH="$electron_dist"
  export ELECTRON_SKIP_BINARY_DOWNLOAD=1
  export ORCA_FORCE_NATIVE_REBUILD=1
  export HUSKY=0
  # Upstream scripts such as build:cli call bare `pnpm`; resolve it to the
  # pinned copy instead of whatever the build host has installed.
  export PATH="$srcdir/pnpm:$PATH"

  install -d "$HOME" "$XDG_CACHE_HOME" "$XDG_DATA_HOME" "$PNPM_HOME" \
    "$npm_config_cache" "$npm_config_store_dir" "$ELECTRON_BUILDER_CACHE"

  # Build the watcher against Arch's native libc and keep electron-builder's
  # extraResources mapping. Upstream's hook targets a portable glibc baseline.
  CARGO_HOME="$srcdir/.cargo" cargo build --locked --release \
    --manifest-path native/orca-sidecar/Cargo.toml
  install -Dm755 native/orca-sidecar/target/release/orca-sidecar \
    "native/orca-sidecar/.build/linux-$journal_arch/orca-sidecar"
  CARGO_HOME="$srcdir/.cargo" cargo build --locked --release \
    --manifest-path native/orca-terminal-host/Cargo.toml
  install -Dm755 native/orca-terminal-host/target/release/orca-terminal-host \
    "native/orca-terminal-host/.build/linux-$journal_arch/orca-terminal-host"

  "${pnpm[@]}" install --frozen-lockfile --ignore-scripts \
    --cpu=current,x64,arm64

  rm -rf node_modules/electron/dist
  ln -s "$electron_dist" node_modules/electron/dist
  printf 'electron' >node_modules/electron/path.txt
  node - "$electron_version" <<'JS'
const fs = require('node:fs')
const path = 'node_modules/electron/package.json'
const pkg = JSON.parse(fs.readFileSync(path, 'utf8'))
pkg.version = process.argv[2]
fs.writeFileSync(path, `${JSON.stringify(pkg, null, 2)}\n`)
JS

  "${pnpm[@]}" rebuild esbuild @parcel/watcher
  "${pnpm[@]}" run postinstall

  # Mobile is a separate workspace; its postinstall generates webview modules.
  (
    cd mobile
    "${pnpm[@]}" install --frozen-lockfile
  )

  local target
  for target in build:cli build:electron-vite build:web-from-renderer build:mobile-web; do
    "${pnpm[@]}" run "$target"
  done
  "${pnpm[@]}" run ensure:electron-runtime

  # System Electron resolves process.resourcesPath under its own install directory.
  # Orca's packaged assets live under /usr/lib/stably-orca instead.
  python - <<'PY'
from pathlib import Path
import re
import subprocess

pattern = re.compile(r"(?<![\w$.])process\.resourcesPath\b")
replacement = "'/usr/lib/stably-orca'"
changed_files = []
changed_references = 0
for path in Path("out").rglob("*.js"):
    data = path.read_text()
    updated, count = pattern.subn(replacement, data)
    if count:
        path.write_text(updated)
        changed_files.append(path)
        changed_references += count
if not changed_files:
    raise SystemExit("compiled output has no process.resourcesPath references")
for path in changed_files:
    subprocess.run(["node", "--check", str(path)], check=True)
print(
    f"patched {changed_references} process.resourcesPath references "
    f"across {len(changed_files)} files"
)
PY

  ORCAD_BUN_EXECUTABLE="$srcdir/bun/bun" \
    "${pnpm[@]}" run build:desktop:bun-aot --smoke
  ORCA_REQUIRE_BUNDLED_BUN_AOT_RUNTIME=1 \
    ORCA_BUNDLED_BUN_AOT_RUNTIME="$PWD/out/desktop-bun-aot/orca-runtime" \
    "${pnpm[@]}" exec electron-builder \
    --config config/electron-builder.config.cjs \
    --linux dir \
    --publish never \
    --config.electronDist="$electron_dist" \
    --config.electronVersion="$electron_version"
}

check() {
  cd "$srcdir/orca-$_commit"

  local wayland_arch
  case $CARCH in
    x86_64) wayland_arch=x64 ;;
    aarch64) wayland_arch=arm64 ;;
    *)
      printf 'ERROR: unsupported Wayland clipboard architecture %s\n' "$CARCH" >&2
      return 1
      ;;
  esac

  python native/wayland-clipboard/protocol_test.py \
    "native/wayland-clipboard/.build/$wayland_arch/orca-wayland-clipboard"
  "native/orca-sidecar/.build/linux-$wayland_arch/orca-sidecar" --version
}

package() {
  cd "$srcdir/orca-$_commit"

  local unpacked=(dist/linux*-unpacked)
  if [[ ${#unpacked[@]} -ne 1 || ! -d ${unpacked[0]} ]]; then
    printf 'ERROR: expected one electron-builder unpacked Linux directory\n' >&2
    return 1
  fi

  local resources="${unpacked[0]}/resources"
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -a "$resources/." "$pkgdir/usr/lib/$pkgname/"
  # electron-builder's Linux output can omit unpacked authoring resources;
  # install the checked-in declarative plugin files explicitly for Node-mode CLI commands.
  install -d "$pkgdir/usr/lib/$pkgname/app.asar.unpacked/resources/plugins"
  cp -a resources/plugins/declarative resources/plugins/types \
    "$pkgdir/usr/lib/$pkgname/app.asar.unpacked/resources/plugins/"
  chmod -R go-w "$pkgdir/usr/lib/$pkgname"

  # System Electron and the Arch package own updates; this marker is only for
  # upstream's AppImage target and must not leak into the installed resources.
  rm -f \
    "$pkgdir/usr/lib/$pkgname/app-update.yml" \
    "$pkgdir/usr/lib/$pkgname/package-type"
  # serve-sim carries macOS helper binaries and authoring sources even in its
  # Linux npm package. They are unreachable on Linux and confuse ELF analysis.
  local serve_sim="$pkgdir/usr/lib/$pkgname/node_modules/serve-sim"
  rm -rf "$serve_sim/Sources"
  rm -f \
    "$serve_sim/bin/serve-sim-bin" \
    "$serve_sim/dist/simcam/libSimCameraInjector.dylib" \
    "$serve_sim/dist/simcam/serve-sim-camera-helper"
  # Keep node-pty's loadable addon, but discard node-gyp/Forge build state,
  # duplicate objects, dependency files and foreign Windows helper payloads.
  local node_modules="$pkgdir/usr/lib/$pkgname/node_modules"
  local node_pty="$node_modules/node-pty"
  rm -f \
    "$node_pty/build/Makefile" \
    "$node_pty/build/binding.Makefile" \
    "$node_pty/build/pty.target.mk" \
    "$node_pty/build/config.gypi" \
    "$node_pty/build/Release/.forge-meta" \
    "$node_pty/build/Release/node-addon-api@"*/node_modules/node-addon-api/node_addon_api_except.stamp.d \
    "$node_pty/node-addon-api@"*/node_modules/node-addon-api/node_addon_api_except.stamp \
    "$node_modules/ssh2/util/pagent.exe"
  find "$node_pty" -type f \
    \( -name 'node_addon_api_except.stamp' \
    -o -name 'node_addon_api_except.stamp.d' \) \
    -delete
  rm -rf \
    "$node_pty/build/Release/.deps" \
    "$node_pty/build/Release/obj.target"

  # Pruning platform-specific npm payloads leaves empty package directories.
  find "$node_modules" -depth -type d -empty -delete

  local pty_addon="$node_pty/build/Release/pty.node"
  [[ -s "$pty_addon" ]] || {
    printf 'ERROR: packaged node-pty addon is missing or empty\n' >&2
    return 1
  }

  local node_pty_build_extras=()
  mapfile -d '' node_pty_build_extras < <(
    find "$node_pty/build" -mindepth 1 \
      ! -path "$node_pty/build/Release" \
      ! -path "$pty_addon" \
      -print0
  )
  if [[ ${#node_pty_build_extras[@]} -ne 0 ]]; then
    printf 'ERROR: packaged node-pty build tree contains unexpected entries:\n' >&2
    printf '  %s\n' "${node_pty_build_extras[@]}" >&2
    return 1
  fi

  local node_pty_metadata=()
  mapfile -d '' node_pty_metadata < <(
    find "$node_pty" \
      \( -name 'Makefile' \
      -o -name 'binding.Makefile' \
      -o -name '*.target.mk' \
      -o -name 'config.gypi' \
      -o -name '.forge-meta' \
      -o -name '*.stamp' \
      -o -name '*.stamp.d' \
      -o -name '.deps' \
      -o -name 'obj.target' \) \
      -print0
  )
  if [[ ${#node_pty_metadata[@]} -ne 0 ]]; then
    printf 'ERROR: packaged node-pty retains build metadata:\n' >&2
    printf '  %s\n' "${node_pty_metadata[@]}" >&2
    return 1
  fi

  local node_pty_zero_files=()
  mapfile -d '' node_pty_zero_files < <(
    find "$node_pty" -type f -empty -print0
  )
  if [[ ${#node_pty_zero_files[@]} -ne 0 ]]; then
    printf 'ERROR: packaged node-pty contains zero-length files:\n' >&2
    printf '  %s\n' "${node_pty_zero_files[@]}" >&2
    return 1
  fi
  [[ -x "$pkgdir/usr/lib/$pkgname/runtime/bun-aot/orca-runtime" ]] || {
    printf 'ERROR: packaged Orca Bun AOT runtime is missing\n' >&2
    return 1
  }
  [[ -x "$pkgdir/usr/lib/$pkgname/bin/orca-ide" ]] || {
    printf 'ERROR: packaged Orca CLI shim is missing\n' >&2
    return 1
  }
  [[ -x "$pkgdir/usr/lib/$pkgname/bin/orca-sidecar" ]] || {
    printf 'ERROR: packaged Orca file watcher is missing\n' >&2
    return 1
  }
  [[ -x "$pkgdir/usr/lib/$pkgname/bin/orca-terminal-host" ]] || {
    printf 'ERROR: packaged Orca terminal host is missing\n' >&2
    return 1
  }
  [[ -x "$pkgdir/usr/lib/$pkgname/bin/orca-worktree-cow-clone" ]] || {
    printf 'ERROR: packaged worktree copy-on-write clone helper is missing\n' >&2
    return 1
  }
  [[ -x "$pkgdir/usr/lib/$pkgname/bin/orca-wayland-clipboard" ]] || {
    printf 'ERROR: packaged Wayland clipboard helper is missing\n' >&2
    return 1
  }
  [[ -f "$pkgdir/usr/lib/$pkgname/computer-use-linux/runtime.py" ]] || {
    printf 'ERROR: packaged Linux computer-use runtime is missing\n' >&2
    return 1
  }

  local speech_modules="$pkgdir/usr/lib/$pkgname/node_modules"
  local transcribe_cpp="$speech_modules/transcribe-cpp"
  [[ -f "$transcribe_cpp/package.json" ]] || {
    printf 'ERROR: packaged transcribe-cpp runtime is missing\n' >&2
    return 1
  }
  [[ -f "$transcribe_cpp/dist/index.js" ]] || {
    printf 'ERROR: packaged transcribe-cpp entry point is missing\n' >&2
    return 1
  }
  [[ -f "$speech_modules/koffi/package.json" ]] || {
    printf 'ERROR: packaged koffi dependency is missing\n' >&2
    return 1
  }

  local koffi_native
  local transcribe_native
  case $CARCH in
    x86_64)
      koffi_native='@koromix/koffi-linux-x64'
      transcribe_native='@transcribe-cpp/linux-x64-cpu-vulkan'
      ;;
    aarch64)
      koffi_native='@koromix/koffi-linux-arm64'
      transcribe_native='@transcribe-cpp/linux-arm64-cpu-vulkan'
      ;;
    *)
      printf 'ERROR: unsupported transcribe-cpp architecture %s\n' "$CARCH" >&2
      return 1
      ;;
  esac
  local koffi_native_dir="$speech_modules/$koffi_native"
  rm -rf "$koffi_native_dir"/musl_*
  find "$koffi_native_dir" -type f -name 'koffi.node' -size +0c -print -quit |
    grep -q . || {
    printf 'ERROR: packaged glibc koffi addon is missing: %s\n' \
      "$koffi_native" >&2
    return 1
  }
  local transcribe_native_dir="$speech_modules/$transcribe_native"
  [[ -f "$transcribe_native_dir/package.json" ]] || {
    printf 'ERROR: packaged transcribe-cpp native package is missing: %s\n' \
      "$transcribe_native" >&2
    return 1
  }
  find "$transcribe_native_dir" -type f -size +0c -print -quit | grep -q . || {
    printf 'ERROR: packaged transcribe-cpp native package is empty: %s\n' \
      "$transcribe_native" >&2
    return 1
  }

  install -Dm755 "$srcdir/stably-orca.sh" "$pkgdir/usr/bin/stably-orca"
  install -Dm755 "$srcdir/orca-ide.sh" "$pkgdir/usr/bin/orca-ide"
  install -Dm755 "$srcdir/stably-orca-serve-systemd" \
    "$pkgdir/usr/lib/$pkgname/stably-orca-serve-systemd"
  install -Dm755 "$srcdir/stably-orca-kwin-display" \
    "$pkgdir/usr/lib/$pkgname/stably-orca-kwin-display"
  install -Dm644 "$srcdir/stably-orca-serve@.service" \
    "$pkgdir/usr/lib/systemd/user/stably-orca-serve@.service"
  install -Dm644 "$srcdir/stably-orca-kwin-virtual@.service" \
    "$pkgdir/usr/lib/systemd/user/stably-orca-kwin-virtual@.service"
  install -Dm644 "$srcdir/stably-orca-serve.env.example" \
    "$pkgdir/usr/share/doc/$pkgname/stably-orca-serve.env.example"
  install -Dm644 "$srcdir/stably-orca-serve-kwin.conf.example" \
    "$pkgdir/usr/share/doc/$pkgname/stably-orca-serve-kwin.conf.example"
  install -Dm644 "$srcdir/stably-orca.desktop" \
    "$pkgdir/usr/share/applications/orca-ide.desktop"
  python - resources/build/icon.png resources/icon.png <<'PY'
from pathlib import Path
import sys

def check_png(path_str, expected_dims):
    path = Path(path_str)
    data = path.read_bytes()[:24]
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise SystemExit(f"Orca icon is not a valid PNG: {path}")
    dimensions = (
        int.from_bytes(data[16:20], "big"),
        int.from_bytes(data[20:24], "big"),
    )
    if dimensions != expected_dims:
        raise SystemExit(f"expected {expected_dims} Orca icon, found {dimensions}: {path}")

check_png(sys.argv[1], (1024, 1024))
check_png(sys.argv[2], (256, 256))
PY
  install -Dm644 resources/icon.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/stably-orca.png"
  install -Dm644 resources/build/icon.png \
    "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/stably-orca.png"
  install -Dm644 resources/icon.png \
    "$pkgdir/usr/share/pixmaps/stably-orca.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  local empty_dirs=()
  mapfile -d '' empty_dirs < <(find "$pkgdir" -type d -empty -print0)
  if [[ ${#empty_dirs[@]} -ne 0 ]]; then
    printf 'ERROR: packaged tree contains empty directories:\n' >&2
    printf '  %s\n' "${empty_dirs[@]}" >&2
    return 1
  fi
}
