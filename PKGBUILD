# Maintainer: callmetango
# Contributor: artist <artist@artixlinux.org>
# Contributor: Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Andreas Radke <andyrtr@archlinux.org>
# Contributor: Laurent Carlier <lordheavym@gmail.com>

pkgname=xlibre-input-libinput
_pkgname=xf86-input-libinput
pkgver=25.0.2
pkgrel=1
pkgdesc="Generic input driver for the XLibre Xserver based on libinput"
arch=('x86_64')
license=('MIT')
url='https://github.com/X11Libre/xf86-input-libinput'
depends=(
	'glibc'
	'libinput'
	'xlibre-xserver'
)
makedepends=(
	'libx11'
	'libxi'
	'meson'
	'X-ABI-XINPUT_VERSION=26.0'
	'xlibre-xserver-devel'
)
provides=('xf86-input-libinput')
conflicts=(
	'X-ABI-XINPUT_VERSION<26'
	'X-ABI-XINPUT_VERSION>=27'
	'xf86-input-libinput'
)
groups=('xlibre-drivers')

_srcver=${pkgver/rc/-rc}

source=("${url}/archive/refs/tags/xlibre-${_pkgname}-${_srcver}.tar.gz")
sha512sums=('2f0155c54054395ff6e2bbc9f277c261dcebde7a967d4f769bc0937090bf0d1cf4006c181cd898dcd1417eb921e0191015811616cf2c62b929a3cfd1bfc37492')

build() {
	arch-meson "$_pkgname-xlibre-$_pkgname-$_srcver" build \
		-D xorg-conf-dir=/usr/share/X11/xorg.conf.d/

	ninja -C build
}

package() {
	DESTDIR="$pkgdir" ninja -C build install
}
