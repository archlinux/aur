# Maintainer: thr <r at sledinmay dot com>
# Contributor: autumnontape <autumn at cyfox dot net>
# Contributor: Frederic Bezies <fredbezies at gmail dot com>
# Contributor: Beej <beej@beej.us>
# Contributor: Michael Smith <michael at diglumi dot com>
# Contributor: Marcin Skory <armitage at q84fh dot net>
# Contributor: Eric Forgeot < http://ifiction.free.fr >

pkgname=gargoyle
pkgver=2026.2
pkgrel=1
pkgdesc="Interactive Fiction multi-interpreter that supports all major IF formats."
arch=('i686' 'x86_64' 'armv6h' 'armv7h' 'aarch64')
url="https://ccxvii.net/gargoyle/"
license=('GPL-2.0-only AND GPL-3.0-only AND LGPL-2.1-or-later AND Artistic-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND MIT AND OFL-1.1 AND LicenseRef-GeneralUser-GS')
depends=('freetype2' 'qt6-base' 'qt6-multimedia' 'fontconfig' 'zlib' 'fmt' 'libopenmpt'
	'libsndfile' 'mpg123' 'hicolor-icon-theme')
makedepends=('cmake' 'pkgconfig')
optdepends=('speech-dispatcher: Text-to-Speech')
conflicts=('gargoyle-mod')
replaces=('gargoyle-mod')
backup=('etc/garglk.ini')
#groups=(inform)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/garglk/garglk/archive/${pkgver}.tar.gz")
sha256sums=('7423157548a8293981a4d437f39a272050d13455b924fc35c6e68f9a96b992a5')

prepare() {
	cd "${srcdir}/garglk-${pkgver}"
	# Extract the license for Git from the readme
	sed -n '/Copyright (c)/,/DEALINGS IN THE SOFTWARE\./p' \
		terps/git/README.txt > terps/git/LICENSE
}

build() {
	cd "${srcdir}/garglk-${pkgver}"
	# the Arch package guidelines say to use
	# /usr/lib instead of /usr/libexec.
	cmake -B build -DSOUND=QT -DIMAGES=QT -DWITH_TTS=DYNAMIC -DCMAKE_INSTALL_LIBEXECDIR=lib \
		-DCMAKE_INSTALL_PREFIX=/usr
	cmake --build build
}

package() {
	cd "${srcdir}/garglk-${pkgver}"
	DESTDIR="$pkgdir/" cmake --install build
	local gsrcdir="${srcdir}/garglk-${pkgver}"

	# Install default config
	install -dm755 "$pkgdir/etc"
	install -m644 "$gsrcdir/garglk/garglk.ini" "$pkgdir/etc"

	# Install licenses
	install -dm755 "$pkgdir/usr/share/licenses/${pkgname}"
	install -m644 "$gsrcdir/License.txt" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
	install -m644 "$gsrcdir/licenses/BSD-2-Clause.txt" "$pkgdir/usr/share/licenses/${pkgname}"
	install -m644 "$gsrcdir/licenses/Go Mono.txt" \
		"$pkgdir/usr/share/licenses/${pkgname}/BSD-3-Clause-Go-Mono.txt"
	install -m644 "$gsrcdir/terps/advsys/LICENSE" \
		"$pkgdir/usr/share/licenses/${pkgname}/BSD-3-Clause-AdvSys.txt"
	install -m644 "$gsrcdir/terps/git/LICENSE" \
		"$pkgdir/usr/share/licenses/${pkgname}/MIT-Git.txt"
	install -m644 "$gsrcdir/terps/glulxe/LICENSE" \
		"$pkgdir/usr/share/licenses/${pkgname}/MIT-Glulxe.txt"
	install -m644 "$gsrcdir/licenses/Charis SIL.txt" \
		"$pkgdir/usr/share/licenses/${pkgname}/OFL-1.1.txt"
	install -m644 "$gsrcdir/licenses/unifont.txt" \
		"$pkgdir/usr/share/licenses/${pkgname}"
	install -m644 "$gsrcdir/licenses/hqx.txt" \
		"$pkgdir/usr/share/licenses/${pkgname}/LGPL-2.1-hqx.txt"
	install -m644 "$gsrcdir/licenses/xbrz.txt" \
		"$pkgdir/usr/share/licenses/${pkgname}/GPL-3.0-xBRZ.txt"
	install -m644 "$gsrcdir/licenses/GeneralUser GS.txt" \
		"$pkgdir/usr/share/licenses/${pkgname}/GeneralUser-GS.txt"
}
