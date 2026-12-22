# Maintainer: Kevin McNamara (github.com/kjmcnamara1)
pkgname=neo-bin
_name=neo
pkgver=0.3.0
pkgrel=1
pkgdesc='Helix-style modal terminal editor built like tmux (prebuilt binary)'
arch=('x86_64')
url='https://github.com/kjmcnamara1/neo'
license=('unknown')
depends=('gcc-libs' 'glibc')
optdepends=('git: install tree-sitter grammars'
            'tree-sitter-cli: build tree-sitter grammars'
            'sudo: open and save root-owned files')
provides=("$_name=$pkgver")
conflicts=("$_name")
_archive="$_name-v$pkgver-x86_64-unknown-linux-gnu"
source=("$_archive.tar.gz::$url/releases/download/v$pkgver/$_archive.tar.gz")
sha256sums=('fbd9f9254524ed9390efa5be800685b5606c98a1da85a0aa9f72de091fc81268')

package() {
  cd "$_archive"
  install -Dm755 bin/neo "$pkgdir/usr/bin/neo"
  install -d "$pkgdir/usr/share/neo"
  cp -R share/neo/runtime "$pkgdir/usr/share/neo/runtime"
  install -Dm644 README.md "$pkgdir/usr/share/doc/neo/README.md"
}
