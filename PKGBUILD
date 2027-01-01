# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-docs binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-docs-bin
_app=soroi-docs
pkgver=0.10.0
pkgrel=1
pkgdesc="Docs: documents on real pages on this computer, .docx and PDF, with optional Soroi sync (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: open .docx files and save .docx and PDF files'
            'wl-clipboard: copy a document as a file'
            'ttf-liberation: look-alikes for Arial, Times New Roman and Courier New')
provides=('soroi-docs')
conflicts=('soroi-docs')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4a4bbe7a65efdd2f0f9351b7a5ad0d9bd4ebcdc19f38349982a22a618d0d2518')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-docs "$pkgdir/usr/bin/soroi-docs"
  install -Dm644 soroi-docs.desktop "$pkgdir/usr/share/applications/soroi-docs.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-docs-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-docs.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-docs.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-docs-256.png "$pkgdir/usr/share/pixmaps/soroi-docs.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
