# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-docs from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-docs
_app=soroi-docs
pkgver=0.10.0
pkgrel=1
pkgdesc="Docs: documents on real pages on this computer, .docx and PDF, with optional Soroi sync"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: open .docx files and save .docx and PDF files'
            'wl-clipboard: copy a document as a file'
            'ttf-liberation: look-alikes for Arial, Times New Roman and Courier New')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('65a40bf10f3536c77804025a895332fcabafbca84a0af0efa70d5a2e2a5c9978')

prepare() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p "$_app"
}

check() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/soroi-docs "$pkgdir/usr/bin/soroi-docs"
  install -Dm644 apps/soroi-docs/assets/soroi-docs.desktop "$pkgdir/usr/share/applications/soroi-docs.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-docs/assets/icons/soroi-docs-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-docs.png"
  done
  install -Dm644 apps/soroi-docs/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-docs.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-docs/assets/icons/soroi-docs-256.png "$pkgdir/usr/share/pixmaps/soroi-docs.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-docs/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
