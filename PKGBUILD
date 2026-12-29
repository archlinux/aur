# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-pdf binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-pdf-bin
_app=soroi-pdf
pkgver=0.5.0
pkgrel=1
pkgdesc="PDF: read, mark up, fill in and rearrange PDFs on this computer, with optional Soroi sync (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT' 'BSD-3-Clause' 'Apache-2.0')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: open and save PDF files'
            'wl-clipboard: copy a PDF as a file'
            'cups: print')
provides=('soroi-pdf')
conflicts=('soroi-pdf')
options=('!debug' '!strip')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('023a739f47ff2438695b3f36c03a629971c4935ab2aa455cf946b3e98a2551ff')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-pdf "$pkgdir/usr/bin/soroi-pdf"
  install -Dm644 lib/libpdfium.so "$pkgdir/usr/lib/soroi-pdf/libpdfium.so"
  install -Dm644 soroi-pdf.desktop "$pkgdir/usr/share/applications/soroi-pdf.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-pdf-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-pdf.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-pdf.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-pdf-256.png "$pkgdir/usr/share/pixmaps/soroi-pdf.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 lib/LICENSE.pdfium "$pkgdir/usr/share/licenses/$pkgname/LICENSE.pdfium"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
