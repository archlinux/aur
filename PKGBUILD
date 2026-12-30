# Maintainer: Kevin McNamara (github.com/kjmcnamara1)
pkgname=rush-sh-bin
_name=rush-sh
_repo=rush
pkgver=0.1.0
pkgrel=1
pkgdesc='Fast interactive shell written in Rust with Ruby syntax and fish-like defaults (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/kjmcnamara1/rush'
license=('MIT')
depends=('gcc-libs' 'glibc' 'ruby')
provides=("$_name=$pkgver" "$_repo=$pkgver")
conflicts=("$_name" 'rush' 'rush-shell')
source_x86_64=("$_repo-v$pkgver-x86_64-unknown-linux-gnu.tar.gz::$url/releases/download/v$pkgver/$_repo-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_repo-v$pkgver-aarch64-unknown-linux-gnu.tar.gz::$url/releases/download/v$pkgver/$_repo-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('ac671ae3be23c6a3fc1a05ecf62f863a77307b6fb53048d134ea068b231ce690')
sha256sums_aarch64=('d7c523f9f15d5cc479ddd99aac7eff21e8858e3f64a0996ce680643538900928')

package() {
  cd "$_repo-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 bin/rush "$pkgdir/usr/bin/rush"
  install -Dm644 share/icons/hicolor/scalable/apps/rush.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rush.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rush/README.md"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/rush/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
