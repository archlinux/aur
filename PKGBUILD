# Maintainer: Gijs Vermeulen <gijsvrm at gmail dot com>
# Contributor: Alexandre Demers <alexandre.f.demers@gmail.com>
# Contributor: Levente Polyak <anthraxx[at]archlinux[dot]org>
# Contributor: Robin Candau <antiz@archlinux.org>

_pkgname=dav1d
pkgname=lib32-dav1d
pkgver=1.6.0
pkgrel=1
pkgdesc="AV1 cross-platform decoder focused on speed and correctness (32-bit)"
url="https://code.videolan.org/videolan/dav1d"
arch=('x86_64')
license=('BSD-2-Clause')
depends=("${_pkgname}>=${pkgver}" 'lib32-gcc-libs' 'lib32-glibc')
makedepends=('meson' 'nasm' 'ninja' 'xxhash')
provides=('libdav1d.so'
          'lib32-libdav1d') # lib32-libheif uses this name
source=("https://downloads.videolan.org/pub/videolan/${_pkgname}/${pkgver}/${_pkgname}-${pkgver}.tar.xz"{,.asc}
        "https://code.videolan.org/videolan/dav1d-test-data/-/archive/${pkgver}/dav1d-test-data-${pkgver}.tar.gz")
sha512sums=('638dab7d1600f9019b17e5cbdf977107b420b143b72f1f18ba1c9b8afb49041143bdefd46d5ee8d3fd0e484aeea693564e8fe152e0a87d75c6418b9eff4504e8'
            'SKIP'
            'aaf3cb166ca88bc2308afdc3fba85ffabc3775167cdff30aebb2d35259f394b267c5455b9d14a83ba23667e2dc56055b841d1c0055c52f9b5efc3a1813259a18')
b2sums=('a81055430f243d0f51f85e047ae31c095375ce0b7668749ee8e8ffc7e6e67d17203a3fd50b5fcb488115edbd7a069aa13f624ec4e1ba7828439f2e7bdea5b00b'
        'SKIP'
        '6724d2f20f0b13c33691b3df50e9d7623bd303291d3f3003f3a087fef02c3502529d7a5c8aec1a29add5bd89296fd92d36aef9448745276b3681efcccfd40469')
validpgpkeys=('65F7C6B4206BD057A7EB73787180713BE58D1ADC') # VideoLAN Release Signing Key

prepare() {
	cd "${_pkgname}-${pkgver}"
	ln -s "${srcdir}/dav1d-test-data-${pkgver}" tests/dav1d-test-data
}

build() {
	export CC='gcc -m32'
	export CXX='g++ -m32'
	export PKG_CONFIG=i686-pc-linux-gnu-pkg-config

	cd ${_pkgname}-${pkgver}
	arch-meson \
		--libdir=/usr/lib32 \
		-Dtestdata_tests='true' \
		build
	ninja -C build
}

check() {
	cd "${_pkgname}-${pkgver}/build"
	meson test --timeout-multiplier 10 # some take over 30 seconds when 32-bit runs in an emulator
}

package() {
	cd "${_pkgname}-${pkgver}"
	DESTDIR="${pkgdir}" ninja -C build install
	mv "${pkgdir}"/usr/bin/dav1d{,-32}
	rm -r "${pkgdir}/usr/include"
	install -Dm 644 COPYING -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
