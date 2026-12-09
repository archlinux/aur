# Maintainer: miloserdev <themarshallelite@gmail.com>
pkgname=fru-git
pkgver=r3.0499b52
pkgrel=1
pkgdesc='IPMI FRU information parser and generator'
arch=('x86_64')
url='https://github.com/miloserdev/fru'
license=('custom')
depends=('cjson')
makedepends=('git' 'pkgconf')
provides=('fru')
conflicts=('fru')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "$pkgname"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "$pkgname"
	make
}

package() {
	cd "$pkgname"
	install -Dm755 fru "$pkgdir/usr/bin/fru"
	install -Dm644 docs/README_EN.md "$pkgdir/usr/share/doc/fru/README_EN.md"
	install -Dm644 docs/README_CN.md "$pkgdir/usr/share/doc/fru/README_CN.md"
}
