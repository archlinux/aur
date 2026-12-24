# Maintainer: HarryLoong <xiangzelong@radxa.com>
#
# Builds the DeepSeek Harness *desktop* application from the upstream repository.
# Upstream ships a Linux packaging target since 0.3.0 (linux-x64, packaged as an
# AppImage); this package keeps only what is still missing on Linux, in
# linux-desktop.patch: the LibreOfficeKit ASAR probe fix that lets conversion fall
# back to the bundled WASM engine, and pnpm invoked without assuming it is a
# JavaScript entry. The installed
# result is the Electron shell plus a complete dsh runtime, with Node.js, pnpm, CPython
# and the Office libraries bundled, so nothing is required from the system at runtime
# beyond the shared libraries listed below.
#
# The build downloads the pinned Electron distribution, the Node.js and CPython
# runtimes, and the Python wheels the bundled payload locks (scripts/primary-runtime/
# lock.json). Those are unlisted sources this PKGBUILD cannot checksum; the
# repository pins every one of them by SHA-256 and the runtime downloader enforces
# the digest before use. A source build takes roughly 15-25 minutes and about 6 GB of
# scratch space.
#
# makepkg reports references to $srcdir inside resources/app.asar. Those are CSS-module
# virtual paths the client bundler writes into `//#region` comments; the same comments
# carry the packaging host's paths in the macOS and Windows releases. Nothing resolves
# them at runtime -- the application locates every file relative to its own directory.

pkgname=deepseek-harness-desktop
_tag=dsh-v0.4.0-alpha.1
pkgver=0.4.0alpha.1
pkgrel=1
pkgdesc='DeepSeek Harness desktop application (Electron shell and bundled dsh runtime)'
arch=('x86_64')
url='https://github.com/deepseek-ai/deepseek-harness'
license=('MIT')
install="$pkgname.install"
depends=(
  'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'gtk3' 'libcups'
  'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
  'libxkbcommon' 'libxrandr' 'mesa' 'nss' 'pango' 'systemd-libs' 'xdg-utils'
)
optdepends=(
  'zenity: native directory dialogs for local directory selection'
  'kdialog: native directory dialogs on Plasma'
)
makedepends=('git' 'nodejs' 'pnpm' 'python')
options=('!strip' '!debug')
source=(
  "$pkgname::git+https://github.com/deepseek-ai/deepseek-harness.git#tag=$_tag"
  'linux-desktop.patch'
)
sha256sums=(
  'SKIP'
  'c38580ba1238d399984c8f5b0ed57ee70a174f3245b5491c91467b07a9eee47c'
)

prepare() {
  cd "$pkgname"

  # makepkg reuses this working copy for a re-run (and --noextract skips the reset):
  # restore the tracked files and drop the file the patch adds, so the patch below
  # always applies to a clean tree.
  git checkout -- .
  rm -f apps/desktop/scripts/linux-runtime-adjustments.ts

  # The LibreOfficeKit ASAR probe fix and pnpm invocation fix.
  patch -Np1 --no-backup-if-mismatch -i "$srcdir/linux-desktop.patch"
}

build() {
  cd "$pkgname"

  # Build with the toolchain the makedepends declare. A different Node earlier in PATH,
  # such as a bundled runtime, carries no Node-API headers and the native addon build
  # needs them; the same lookup also fixes which pnpm bootstraps the workspace.
  export PATH="/usr/bin:$PATH"

  # A compile cache (NODE_COMPILE_CACHE) belongs to the user's environment, not to a build:
  # upstream CI enables one, and this build runs hundreds of concurrent Node children that
  # would share a single cache directory.
  export NODE_DISABLE_COMPILE_CACHE=1

  # The repository pins its own pnpm through packageManager; the system package bootstraps it.
  pnpm install --frozen-lockfile

  # Assemble the unpacked application: the Electron shell, the dsh runtime with its
  # production dependency closure, and the bundled Node.js/pnpm/CPython payload. The
  # target runs its own packed-runtime smoke checks -- native module loading, a real
  # image decode, a PTY, ripgrep, and a DOCX/XLSX/PPTX to PDF conversion through the
  # bundled Python -- and fails the build when any of them fails. An unsigned local
  # build needs no release preset and therefore no update feed or policy service.
  pnpm --filter @deepseek-ai/dsh-desktop run package:linux:x64:local -- --dir
}

package() {
  cd "$pkgname"
  local appdir=apps/desktop/.desktop-build/targets/linux-x64/unsigned-artifacts/linux-unpacked
  local desktop=deepseek-ai-dsh-desktop

  # Arch layout: private application payload under /usr/lib, entry point in /usr/bin.
  install -d "$pkgdir/usr/lib/$pkgname" "$pkgdir/usr/bin"
  cp -a "$appdir/." "$pkgdir/usr/lib/$pkgname/"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<'EOF'
#!/bin/sh
# Chromium's sandbox uses unprivileged user namespaces, which Arch enables by default;
# pass --no-sandbox only if the kernel reports them as unavailable.
exec /usr/lib/deepseek-harness-desktop/deepseek-harness "$@"
EOF

  # The file name matches the application's Wayland app id, so desktop shells and
  # window lists can map a running window back to this entry and its icon.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$desktop.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=DeepSeek Harness
Comment=DeepSeek Harness desktop application
Exec=$pkgname %U
Icon=deepseek-harness
Terminal=false
StartupNotify=true
StartupWMClass=$desktop
Categories=Development;
Keywords=AI;agent;deepseek;harness;dsh;
MimeType=x-scheme-handler/dsh;
EOF

  install -Dm644 apps/desktop/resources/icon.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/deepseek-harness.png"
  # The same artwork as a vector, which is what icon themes prefer at every size.
  install -Dm644 apps/desktop/resources/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/deepseek-harness.svg"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
