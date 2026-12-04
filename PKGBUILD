# shellcheck disable=SC2034,SC2154,SC2164
# Old maintainer: IronVeil <linux at ironveil dot anonaddy dot me>
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=crystal-remix-icon-theme-git
pkgver=2.8.r0.gf8863b5
pkgrel=1
pkgdesc='A remixed Crystal icon theme for KDE Plasma 5'
arch=('any')
license=('LGPL')
url="https://www.pling.com/p/1226130"
makedepends=('git')
provides=('crystal-remix-icon-theme')
conflicts=('crystal-remix-icon-theme')
source=("$pkgname::git+https://github.com/dangvd/crystal_remix.git")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/$pkgname"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
	cd "$srcdir/$pkgname"
	local _dest="$pkgdir/usr/share/icons/crystal-remix"
	install -Dm644 index.theme "$_dest/index.theme"
	cp -r --no-preserve=ownership [0-9]*x[0-9]*/ "$_dest/"
	find "$_dest" -type d -exec chmod 755 {} +
	find "$_dest" -type f -exec chmod 644 {} +
	install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
