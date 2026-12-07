# Maintainer:  Dessa Simpson <dxs@k7dxs.net>
# Contributor: Dessa Simpson <dxs@k7dxs.net>
pkgname=pat-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="A modern Winlink client"
arch=('i686' 'x86_64' 'armhf' 'armv6h')
url="http://getpat.io"
license=('MIT')
provides=('pat')
conflicts=('pat')
optdepends=('gpsd>=2.90'
            'hamlib>=1.2'
            'ncurses')
options=('!strip' '!emptydirs')
source_i686=("https://github.com/la5nta/pat/releases/download/v${pkgver}/pat_${pkgver}_linux_i386.deb")
source_x86_64=("https://github.com/la5nta/pat/releases/download/v${pkgver}/pat_${pkgver}_linux_amd64.deb")
source_armhf=("https://github.com/la5nta/pat/releases/download/v${pkgver}/pat_${pkgver}_linux_armhf.deb")
source_armv6h=("https://github.com/la5nta/pat/releases/download/v${pkgver}/pat_${pkgver}_linux_armhf.deb")
sha512sums_i686=('75fe0192078806685f8758a2688af337508d1516e00880f7937c4a5fd4be26de19bcc6a76e3f47b815292b5a378a62d1044b82184300e46c2665ef2f6971f5c2')
sha512sums_x86_64=('71470fb4a56ed8688fe0c59857f07a0c42033ff1c362383225b22178308153a36176e26a25b287b4b09f75d3d13d1d7fb7bd89b1e8caf31c085a0379e95321f8')
sha512sums_armhf=('1c55c8dc1b7c2bf274f04ffa43d7a81a74dcf1394bb0936c6d165679a4806ba73195d05f54f010e4e8147233fe52618bc7fbe6d91877939bab6e6d5146bc2623')
sha512sums_armv6h=('1c55c8dc1b7c2bf274f04ffa43d7a81a74dcf1394bb0936c6d165679a4806ba73195d05f54f010e4e8147233fe52618bc7fbe6d91877939bab6e6d5146bc2623')

package() {
	# Extract package data
	tar xf data.tar.xz -C "${pkgdir}"

	# Fix directories structure differencies
	cd "${pkgdir}"

	mkdir -p usr/lib 2> /dev/null; mv lib/* usr/lib; rm -rf lib

	cd ..
}
