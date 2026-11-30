# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>
# Contributor: Ikosse <andre.lofgren@mailbox.org>

pkgname=harbour-amazfish
pkgver=3.0.0
pkgrel=1
pkgdesc="Companion application for Huami Devices and the Pinetime Infinitime"
arch=('x86_64' 'aarch64')
url="https://github.com/piggz/harbour-amazfish"
license=('GPL-3.0-only')
depends=(
	'qt5-base'
	'karchive5'
	'kdb'
	'kcontacts5'
	'qt5-location'
	'qt5-connectivity'
	'amber-mpris-qt5'
	'nemo-qml-plugin-dbus-qt5'
	'kirigami2'
	'bluez-qt5'
)
makedepends=('git' 'cmake')
source=("${pkgname}::https://github.com/piggz/$pkgname/archive/refs/tags/$pkgver.tar.gz")
sha512sums=('4c8c75342e22dc227656083a5df6465f4e25f4e463ceac54f7312a526204cebe7de8c3ad16ee88fdf8ccf2848943a7262f8776d3edd636371e8f2df5caf3b829')

prepare() {
	cd "$srcdir/$pkgname-$pkgver"

	if [ ! -d "./.git" ]; then
		git init
	fi

	if [ ! -f "./qble/.git" ]; then
		rm -rf qble
		git submodule add https://github.com/piggz/qble.git qble
		cd qble
		git checkout 2657063
		cd ..
	fi

	if [ ! -f "./daemon/libwatchfish/.git" ]; then
		rm -rf daemon/libwatchfish
		git submodule add https://github.com/piggz/libwatchfish.git \
			daemon/libwatchfish
		cd daemon/libwatchfish
		git checkout 825e014
		cd ../..
	fi

	if [ ! -f "./daemon/Qt-AES/.git" ]; then
		rm -rf daemon/Qt-AES
		git submodule add https://github.com/bricke/Qt-AES.git daemon/Qt-AES
		cd daemon/Qt-AES
		git checkout 04f16b2
		cd ../..
	fi

	sed -zi \
		's;install(FILES ${CMAKE_CURRENT_BINARY_DIR}/harbour-amazfish.service\n    DESTINATION  ${CMAKE_INSTALL_PREFIX}/lib/systemd/user);;g' \
		./daemon/CMakeLists.txt
	sed -zi \
		's;install(FILES ${o2_HDRS}\n    DESTINATION ${CMAKE_INSTALL_PREFIX}/include/o2\n);;g' \
		./ui/o2/src/CMakeLists.txt
}

build () {
	cd "$srcdir/$pkgname-$pkgver"
	mkdir -p build
	cd build
	cmake -DFLAVOR=kirigami -DCMAKE_INSTALL_PREFIX=/usr ..
	make
}

package() {
	cd "$srcdir/$pkgname-$pkgver/build"
	cmake --install . --prefix "${pkgdir}/usr"

	install -D -m644 "./daemon/harbour-amazfish.service" \
		"${pkgdir}/usr/lib/systemd/user/harbour-amazfish.service"
}
