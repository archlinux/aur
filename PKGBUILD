# Maintainer: kinker31 <dp223171@gmail.com>
#Thanks for lettin' me borrow some of your code, Mike Cuche <mike@cuche.cc>
pkgname=nyan-doom-git
pkgver=r10575.2d3ef59b1
pkgrel=2
pkgdesc="A cuddly fork of DSDA, with an emphasis on innovative and QoL features. (Git Version)"
arch=('x86_64')
url="https://github.com/andrikpowell/nyan-doom"
license=('GPL2')
depends=('glu' 'libspng' 'sdl3' 'libebur128' 'openal' 'libzip' 'libsndfile' 'hicolor-icon-theme')
optdepends=('fluidsynth' 'libmad' 'libxmp' 'dumb' 'portmidi' 'discord-rpc' )
makedepends=('cmake' 'imagemagick')
source=("git+https://github.com/andrikpowell/nyan-doom.git")
sha256sums=('SKIP')

pkgver() {
  cd nyan-doom
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	local _cmake_opts=(
		-Wno-dev
		-DCMAKE_INSTALL_PREFIX=/usr
		-DCMAKE_BUILD_TYPE=Release
	)
	cd "${srcdir}/nyan-doom-${pkgver}/prboom2"  
	if [[ -f /usr/include/discord_rpc.h ]]; then
		_cmake_opts+=(-DWITH_DISCORD_RPC=ON)
	else
		_cmake_opts+=(-DWITH_DISCORD_RPC=OFF)
	fi
	cmake . "${_cmake_opts[@]}"
	make
}

package() {
  cd "${srcdir}/nyan-doom/prboom2"
  make DESTDIR="${pkgdir}" install
  install -Dm644 ICONS/nyan-doom.png "${pkgdir}"/usr/share/pixmaps/nyan-doom.png
  install -Dm644 ICONS/nyan-doom.desktop "${pkgdir}"/usr/share/applications/nyan-doom.desktop
}
