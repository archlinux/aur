# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=deps-fnl
pkgver=0.2.11
pkgrel=1
pkgdesc="Dependency and PATH manager for Fennel projects"
arch=('any')
url="https://codeberg.org/andreyorst/deps.fnl"
license=('MIT')
depends=('fennel' 'git')
optdepends=('luarocks: for Lua rock dependencies')
conflicts=('deps-fnl-git')
source=("${pkgname}-${pkgver}.tar.gz::https://codeberg.org/andreyorst/deps.fnl/archive/${pkgver}.tar.gz")
sha256sums=('f73d2e79eccd27cad19b1a5f29cd949ec63f06051056ba0e6c8535fcf3b4addb')

package() {
	cd "deps.fnl"
	install -Dm755 deps "$pkgdir/usr/bin/deps"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
