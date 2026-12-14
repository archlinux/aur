# Maintainer: Ricardo Simões
# Contributor: Mark Wagie <mark dot wagie at tutanota dot com>
# Contributor: ValHue <vhuelamo at gmail dot com>

pkgname=cover-thumbnailer-git
pkgver=0.10.4.r0.gcbecb9a
pkgrel=1
pkgdesc="Generates folder thumbnails for various file browsers"
arch=(any)
url="https://github.com/flozz/cover-thumbnailer"
license=(GPL-3.0-or-later)
depends=(glib2 gtk3 python python-gobject python-pillow)
makedepends=(git)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "${pkgname%-git}"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
	cd "${pkgname%-git}"
	install -Dm755 cover-thumbnailer.py "$pkgdir/usr/bin/cover-thumbnailer"
	install -Dm755 cover-thumbnailer-gui.py "$pkgdir/usr/bin/cover-thumbnailer-gui"
	install -Dm644 share/* -t "$pkgdir/usr/share/cover-thumbnailer/"
	install -Dm644 man/*.1 -t "$pkgdir/usr/share/man/man1/"
	install -Dm644 README.md -t "$pkgdir/usr/share/doc/cover-thumbnailer/"
	find locale -name '*.po' -print | while read -r f; do
		_targetdir="$pkgdir/usr/share/locale/$(basename "$f" .po)/LC_MESSAGES/"
		install -dm755 "$_targetdir"
		msgfmt "$f" -o "$_targetdir/cover-thumbnailer-gui.mo"
	done
	install -Dm644 freedesktop/cover-thumbnailer-gui.desktop -t "$pkgdir/usr/share/applications/"
	install -Dm644 freedesktop/cover.thumbnailer -t "$pkgdir/usr/share/thumbnailers/"
}
