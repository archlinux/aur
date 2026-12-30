# Maintainer: Fabio Gomes da Silva <fabiogsilva@disroot.org>
# O programa já compilado, tirado do pacote que o compilar.yml anexa ao Release.

pkgname=henwatch-ps5-bin
_name=henwatch-ps5
pkgver=0.8.0
pkgrel=1
pkgdesc='Avisa quando os projetos de homebrew do PS5 mudam no GitHub (já compilado)'
arch=('x86_64')
url='https://github.com/fabiogomes95/henwatch-ps5'
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'qt6-base' 'qt6-declarative' 'qt6-svg')
provides=("$_name=$pkgver")
conflicts=("$_name")
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_name-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('2b524b1361c0508708c204e3f24aa08743632d3400d70131866d3d4dce008538')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
}
