# Maintainer: taotieren <admin@taotieren.com>

pkgname=ter-music
pkgver=26.4.1.0
pkgrel=1
pkgdesc="This is a music player that can be used in the terminal~"
arch=($CARCH)
url="https://github.com/YXZL985/ter-music"
license=('GPL-3.0-or-later')
provides=(${pkgname} ${pkgname}-cn)
conflicts=(${pkgname} ${pkgname}-cn)
#replaces=(${pkgname})
_pydeps=(
    cheroot
    paramiko
    pyftpdlib
    wsgidav
)
depends=(
    curl
    dbus
    ffmpeg
    hicolor-icon-theme
    ncurses
    libpng
    libjpeg-turbo
    sqlite
    zlib
# ter-music-server
    impacket
    python
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    cmake
    ninja
    pkgconf
)
backup=()
options=(!debug)
#install=${pkgname}.install
source=("${pkgname}::git+${url}.git#tag=v${pkgver}")
sha256sums=('9aa5210306b39c7e6142b96261620c7f8ee9dbded3f097269e996aef8681ee98')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
    cd "${srcdir}/${pkgname}"
    find . -type f \( -name "*.c" -o -name "*.h" \) -print0 \
        | xargs -0 -r sed -i 's|#include <ncursesw/\([^>]*\)>|#include <\1>|g'
}

build() {
    cd "${srcdir}/${pkgname}/"
    cmake -B build \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_BUILD_TYPE=Release \
        -G Ninja \
        -Wno-dev
    ninja -C build
}

package() {
    DESTDIR="${pkgdir}" ninja -C "${srcdir}"/${pkgname}/build install

    cd "${srcdir}"/${pkgname}
    install -vDm755 tools/start-server.py "${pkgdir}/usr/bin/${pkgname}-server"
    install -vdm755 "${pkgdir}/usr/share/doc/${pkgname}/"
    cp -rv docs/* "${pkgdir}/usr/share/doc/${pkgname}/"
    install -vDm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
