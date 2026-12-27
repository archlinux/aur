# Maintainer: Nico <d3sox at protonmail dot com>
# Contributor: scrouthtv <scrouthtv 0x40 gmail 0x2e com>
# Contributor: Francois Boulogne <fboulogne at april dot org>

pkgname=pdf2htmlex
_p2hname=pdf2htmlEX
pkgver=0.18.8.rc1
pkgrel=6
_popplerver=0.89.0
_popplerurl="https://poppler.freedesktop.org/poppler"
_popplerdataver=0.4.9
_popplerdataurl="https://poppler.freedesktop.org/poppler-data"
_fontforgever=20200314
_fontforgeurl="https://github.com/fontforge/fontforge/archive"
pkgdesc="Convert PDF to HTML without losing text or format."
arch=('x86_64')
url="https://github.com/pdf2htmlEX/pdf2htmlEX"
license=('GPL-3.0-or-later')
depends=('fontconfig' 'freetype2' 'libjpeg-turbo' 'cairo' 'python3' 'libxml2' 'libiconv' 'libgcc' 'libstdc++')
# gnu-libiconv-dev libpng-dev glib-dev libxml2-dev
makedepends=('cmake' 'git' 'glib2-devel')
# pkgconfig ruby openjdk8 jq
optdepends=('ttfautohint: Provides automated hinting process for web fonts')
source=("$_p2hname-poppler-$_popplerver.tar.xz::$_popplerurl-$_popplerver.tar.xz"
        "$_p2hname-poppler-data-$_popplerdataver.tar.gz::$_popplerdataurl-$_popplerdataver.tar.gz"
        "$_p2hname-fontforge-$_fontforgever.tar.gz::$_fontforgeurl/$_fontforgever.tar.gz"
        "$_p2hname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "50-disable-pdf2htmlex-tests.patch"
        "poppler-private.patch"
        "StringFormatter.patch"
        "StringFormatter_h.patch"
        "popplerFlags" "fontforgeFlags")
sha256sums=('fba230364537782cc5d43b08d693ef69c36586286349683c7b127156a8ef9b5c'
            '1f9c7e7de9ecd0db6ab287349e31bf815ca108a5a175cf906a90163bdbe32012'
            'ad0eb017379c6f7489aa8e2d7c160f19140d1ac6351f20df1d9857d9428efcf2'
            'a1d320f155eaffe78e4af88e288ed5e8217e29031acf6698d14623c59a7c5641'
            '28d81fc2344dc3a612886e2e159d8bdd0da8de62b28cb2ef16a45b1ccf364af4'
# above: 50.patch -- below: popplerFlags
            'fae07ecef209ae212fa71dc3ab23a35b6d7754d942ce7ee78a8ffcb090f13c30'
            '2c2231ef294fcd8048614731644b7c49341f4b38a52cb3196dc51aa353dc2505'
            '8cdc16f9738cb95b3f1585f8d6f93851c68c3541e81fcabac8d3f0c5a8520c15'
            '55558182468c5b96a0c0ed0c3ce7d936c906d1cf3ec232d0a37735cdd8190a10'
            '35e431f050037d653a61654f9d9d3a13fe790178f4803ce045964fed4d9b7228')

prepare() {
	cd "$_p2hname-$pkgver"
    patch "pdf2htmlEX/CMakeLists.txt" "${srcdir}/50-disable-pdf2htmlex-tests.patch"
	rm -rf "poppler/" "poppler-data/" "fontforge/"
	mv "../poppler-$_popplerver/" "poppler/"
	mv "../poppler-data-$_popplerdataver/" "poppler-data/"
	mv "../fontforge-$_fontforgever/" "fontforge/"
	rm -rf "pdf2htmlEX/build"

    rm -f fontforge/po/fr.po fontforge/po/it.po
    sed -i '/fr/d;/it/d' fontforge/po/LINGUAS

    patch "poppler/glib/poppler-private.h" "${srcdir}/poppler-private.patch"
    patch "pdf2htmlEX/src/StringFormatter.cc" "${srcdir}/StringFormatter.patch"
    patch "pdf2htmlEX/src/StringFormatter.h" "${srcdir}/StringFormatter_h.patch"
}

build() {
	cd "$_p2hname-$pkgver"
	# ignore the commented flags using grep
	cmake -S poppler -B poppler/build -DCMAKE_POLICY_VERSION_MINIMUM=3.5 $(grep -v "^#" "${srcdir}/popplerFlags")
	cmake --build poppler/build

	cmake -S fontforge -B fontforge/build -DCMAKE_POLICY_VERSION_MINIMUM=3.5 $(grep -v "^#" "${srcdir}/fontforgeFlags")
	cmake --build fontforge/build

	local glib_cflags
	glib_cflags=$(pkg-config --cflags glib-2.0 gio-2.0)
	# upstream reads the version shown by --version from the environment
	PDF2HTMLEX_VERSION="$pkgver" cmake -S pdf2htmlEX -B pdf2htmlEX/build -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_C_FLAGS="${CFLAGS} ${glib_cflags}" \
		-DCMAKE_CXX_FLAGS="${CXXFLAGS} ${glib_cflags}"
	cmake --build pdf2htmlEX/build
}

package() {
	cd "$_p2hname-$pkgver"
	DESTDIR="${pkgdir}" cmake --install pdf2htmlEX/build
	# GPL is in the common licenses package, so no license file is installed
}
