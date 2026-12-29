# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-pdf from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-pdf
_app=soroi-pdf
pkgver=0.5.0
pkgrel=1
pkgdesc="PDF: read, mark up, fill in and rearrange PDFs on this computer, with optional Soroi sync"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT' 'BSD-3-Clause' 'Apache-2.0')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: open and save PDF files'
            'wl-clipboard: copy a PDF as a file'
            'cups: print')
makedepends=('cargo')
# PDF renders and writes PDFs with PDFium. pdfium-render expects the API of this build.
_pdfium="https://github.com/bblanchon/pdfium-binaries/releases/download/chromium/8179"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
source_x86_64=("pdfium-linux-x64-8179.tgz::$_pdfium/pdfium-linux-x64.tgz")
source_aarch64=("pdfium-linux-arm64-8179.tgz::$_pdfium/pdfium-linux-arm64.tgz")
sha256sums=('b6a4c6f9795d3e94448fc4774addc18d05e160cbb5414ea430dd63c27d2a0e8a')
sha256sums_x86_64=('b4766a6bf2856efbcc6c3cc7d6ae9022bdc6bb36ddc1acdd92d1f1873f773f4b')
sha256sums_aarch64=('18bb6d568257b28d14f6c3b8bfb48caf73d4615b319ca4d43b424c2a03431d9f')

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
  SOROI_PDFIUM="$srcdir/lib/libpdfium.so" cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/soroi-pdf "$pkgdir/usr/bin/soroi-pdf"
  install -Dm644 "$srcdir/lib/libpdfium.so" "$pkgdir/usr/lib/soroi-pdf/libpdfium.so"
  install -Dm644 apps/soroi-pdf/assets/soroi-pdf.desktop "$pkgdir/usr/share/applications/soroi-pdf.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-pdf/assets/icons/soroi-pdf-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-pdf.png"
  done
  install -Dm644 apps/soroi-pdf/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-pdf.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-pdf/assets/icons/soroi-pdf-256.png "$pkgdir/usr/share/pixmaps/soroi-pdf.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.pdfium"
  install -Dm644 apps/soroi-pdf/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
