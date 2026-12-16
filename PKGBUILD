# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=deps-fnl-git
pkgver=0.2.10.r5.g62a725b
pkgrel=1
pkgdesc="Dependency and PATH manager for Fennel projects"
arch=('any')
url="https://codeberg.org/andreyorst/deps.fnl"
license=('MIT')
depends=('fennel' 'git')
optdepends=('luarocks: for Lua rock dependencies')
provides=('deps-fnl')
conflicts=('deps-fnl')
source=("${pkgname}::git+https://codeberg.org/andreyorst/deps.fnl.git")
sha256sums=('SKIP')

pkgver() {
	cd "${pkgname}"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
	cd "${pkgname}"
	install -Dm755 deps "$pkgdir/usr/bin/deps"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
