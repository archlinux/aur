# Maintainer: Alexander Jacocks <alexander@redhat.com>
# Contributor: Lili1228 <aur at lili dot lgbt>
pkgname=es40
pkgver=0.96
pkgrel=1
pkgdesc='AlphaServer ES40 emulator'
arch=('x86_64' 'aarch64') # aarch64 not tested but there's a macOS version
url='https://github.com/ES40-Emu/es40'
license=('GPL-2.0-or-later')
depends=('libpcap' 'sdl3' # explicit
'glibc' 'libgcc' 'libstdc++') # implicit
makedepends=('cmake>=3.24' 'git' 'libxt')
provides=('es40')
conflicts=('es40')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ES40-Emu/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('b8d262fc859685dbd000a1c5a0ee3d70be3d9869a4057125cc3069fabbf90dc6c58309fbd34d0a72492fe06bc1c4856b15069969f61bda3d6e3cfc30ccd835ea')

build() {
	cmake -Bbuild -S${pkgname}-${pkgver} -DES40_DISABLE_LSS_LSM=on -DES40_DISABLE_IDB=on
	cmake --build build
}

package() {
# cmake --install does nothing
	install -Dt "${pkgdir}/usr/bin" build/es40{,-cfg}
}
