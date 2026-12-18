# Maintainer: YageGeng <icoderdev@outlook.com>
pkgname=skills-manager-fork-git
pkgver=1.46.0.r744.ga1083f8
pkgrel=1
pkgdesc='AI agent skills manager with native Linux window decorations (development version)'
arch=('x86_64' 'aarch64')
url='https://github.com/YageGeng/skills-manager'
license=('MIT')
# GCC LTO archives from bundled C libraries cannot be linked by Rust's LLVM linker.
options=('!lto' '!debug')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'openssl' 'libgcc' 'glibc' 'xdg-utils' 'hicolor-icon-theme')
makedepends=('patch' 'git' 'rust' 'cargo' 'nodejs' 'npm' 'pkgconf')
provides=('skills-manager')
conflicts=('skills-manager' 'skills-manager-bin' 'skills-manager-git')
source=("skills-manager::git+$url.git#branch=main" "skills-manager.desktop" "tauri-wayland.patch")
sha256sums=('SKIP' 'e3edc317ed8d6bc28d6ed3026c801bae072ce57b35942037a981e34a7ef44a92' 'd317385a3280920a6fbb0186b976ba7fff354c37233ef3816af86f4a1ad01abd')

# Use source metadata and commit count because fork tags may lag behind upstream releases.
pkgver() {
  cd "$srcdir/skills-manager"
  printf '%s.r%s.g%s' "$(node -p 'JSON.parse(require("fs").readFileSync("package.json", "utf8")).version')" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

# Install locked frontend dependencies before building the Tauri application.
prepare() {
  cd "$srcdir/skills-manager"
  # Tao >= 0.36 enables KWin server-side decorations; keep the resolved upgrade reproducible.
  git apply "$srcdir/tauri-wayland.patch"
  npm ci --no-audit --no-fund
}

# Build GUI and CLI from the same revision without platform installers or signing.
build() {
  # Use Arch OpenSSL to avoid duplicate vendored OpenSSL symbols in the shared Tauri library.
  export OPENSSL_NO_VENDOR=1
  cd "$srcdir/skills-manager"
  npm run tauri -- build --no-bundle -- --locked
  cargo build --manifest-path src-tauri/Cargo.toml --release --locked --bin skills-manager-cli
}

# Install binaries, desktop integration and the source license under pacman ownership.
package() {
  cd "$srcdir/skills-manager"
  install -Dm755 src-tauri/target/release/skills-manager "$pkgdir/usr/bin/skills-manager"
  install -Dm755 src-tauri/target/release/skills-manager-cli "$pkgdir/usr/bin/skills-manager-cli"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  for size in 32 64 128; do
    install -Dm644 "src-tauri/icons/${size}x${size}.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/skills-manager.png"
  done
  install -Dm644 "$srcdir/skills-manager.desktop" "$pkgdir/usr/share/applications/skills-manager.desktop"
}
