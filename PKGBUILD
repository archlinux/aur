# Maintainer: nightranger73 <https://github.com/nightranger73>
pkgname=notecatcher-git
pkgver=0.2.6.r21.gbc8e6ef
pkgrel=1
pkgdesc="A multi-platform, hierarchical note-taking application — a lighter alternative to Joplin and Obsidian with note synchronization and browser extensions"
arch=('x86_64' 'aarch64')
url="https://github.com/nightranger73/NoteCatcher"
license=('GPL-3.0-only')
depends=(
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'librsvg'
  'openssl'
  'webkit2gtk-4.1'
)
makedepends=(
  'cargo'
  'cmake'
  'git'
  'nodejs'
  'pkgconf'
  'pnpm'
  'rust'
)
optdepends=(
  'firefox: load the bundled Firefox Web Clipper from /usr/share/notecatcher/extensions/firefox-mv2'
  'chromium: load the bundled Chrome Web Clipper from /usr/share/notecatcher/extensions/chrome-mv3'
)
provides=('notecatcher')
conflicts=('notecatcher')
options=('!lto')
source=("${pkgname}::git+https://github.com/nightranger73/NoteCatcher.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  local tag rev hash
  tag="$(git tag --list --merged HEAD --sort=-v:refname | grep -E '^[vV]?[0-9]+\.' | head -n 1 | sed 's/^[vV]//;s/-/./g')"
  if [[ -z "$tag" ]]; then
    tag="0.2.6"
  fi
  rev="$(git rev-list --count HEAD)"
  hash="$(git rev-parse --short=7 HEAD)"
  # Produces e.g. 0.2.5.2.r42.g1a2b3c4 (latest version tag + total progressive commits since repo start)
  printf "%s.r%s.g%s" "$tag" "$rev" "$hash"
}

prepare() {
  cd "$srcdir/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  pnpm install --frozen-lockfile || pnpm install
  cargo fetch --manifest-path apps/app/src-tauri/Cargo.toml --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=apps/app/src-tauri/target

  # 1. Build Tauri frontend (React + Vite + CodeMirror 6)
  pnpm --filter @notecatcher/app build

  # 2. Build native Linux Tauri binary with embedded frontend assets (custom-protocol)
  cargo build --release --offline --features custom-protocol --manifest-path apps/app/src-tauri/Cargo.toml

  # 3. Build Firefox and Chrome Web Clipper extensions
  pnpm build:ext:chrome
  pnpm build:ext:firefox
}

check() {
  cd "$srcdir/$pkgname"
  pnpm test
}

package() {
  cd "$srcdir/$pkgname"

  # Main application binary
  install -Dm755 "apps/app/src-tauri/target/release/notecatcher-app" \
    "$pkgdir/usr/bin/notecatcher"

  # Desktop entry & application icons
  install -Dm644 "packaging/arch/notecatcher.desktop" \
    "$pkgdir/usr/share/applications/notecatcher.desktop"
  install -Dm644 "apps/app/src-tauri/icons/32x32.png" \
    "$pkgdir/usr/share/icons/hicolor/32x32/apps/notecatcher.png"
  install -Dm644 "apps/app/src-tauri/icons/128x128.png" \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/notecatcher.png"

  # Bundled browser extensions (unpacked, ready to load in Chrome/Chromium and Firefox)
  install -dm755 "$pkgdir/usr/share/notecatcher/extensions"
  cp -r "apps/extension/.output/chrome-mv3" "$pkgdir/usr/share/notecatcher/extensions/chrome-mv3"
  cp -r "apps/extension/.output/firefox-mv2" "$pkgdir/usr/share/notecatcher/extensions/firefox-mv2"

  # External JSON locale files (en, it, fr, de, es, pt, zh, ko)
  install -dm755 "$pkgdir/usr/share/notecatcher/locales"
  install -Dm644 packages/i18n/locales/*.json "$pkgdir/usr/share/notecatcher/locales/"

  # Documentation & license
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "docs/sync-setup.md" "$pkgdir/usr/share/doc/$pkgname/sync-setup.md"
}
