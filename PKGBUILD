# Maintainer: Peter Mattern <pmattern at arcor dot de>
# Contributor: Ansgar Taflinski <ataflinski at uni-koblenz dot de>
# Contributor: Jordy van Wolferen <jordy at kluisip dot nl>

_pkgname=xf86-video-qxl
pkgname="${_pkgname}"-git
pkgver=0.1.6.r11.g4588d93
pkgrel=1
pkgdesc='X Window System QXL driver including Xspice server'
arch=('i686' 'x86_64' 'aarch64')
url='https://www.spice-space.org'
license=('MIT')
depends=('spice-git' 'libxfont2')
optdepends=('python: Xspice server')
makedepends=('git' 'xorg-server-devel' 'X-ABI-VIDEODRV_VERSION=28.0' 'spice-protocol-git' 'libcacard')
provides=("${_pkgname}")
conflicts=("${_pkgname}" 'X-ABI-VIDEODRV_VERSION<28' 'X-ABI-VIDEODRV_VERSION>=29')
source=("git+https://gitlab.freedesktop.org/xorg/driver/${_pkgname}.git")
sha256sums=('SKIP')

pkgver() {
    cd ${_pkgname}
    git describe --always | sed 's/xf86-video-qxl.//;s/-/.r/;s/-/./'
}

build() {
    cd ${_pkgname}

    # Since pacman 5.0.2-2, hardened flags are now enabled in makepkg.conf
    # With them, module fail to load with undefined symbol.
    # See https://bugs.archlinux.org/task/55102 / https://bugs.archlinux.org/task/54845
    export CFLAGS=${CFLAGS/-fno-plt}
    export CXXFLAGS=${CXXFLAGS/-fno-plt}
    export LDFLAGS=${LDFLAGS/-Wl,-z,now}

    ./autogen.sh --prefix=/usr --enable-xspice=yes --enable-ccid
    make
}

package() {
    cd ${_pkgname}
    make DESTDIR="${pkgdir}" install
    install -D -m644 "${srcdir}"/${_pkgname}/COPYING \
      "${pkgdir}"/usr/share/licenses/${pkgname}/LICENSE
}
