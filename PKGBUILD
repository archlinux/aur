# Maintainer: Petr Špaček <pspacek@isc.org>
pkgname=dnsshotgun-git
pkgver=20240219.r131.60b34a8
pkgrel=1
pkgdesc="High-performance realistic DNS benchmarking tool"
arch=('x86_64')
url="https://gitlab.nic.cz/knot/shotgun"
license=('GPL-3.0-or-later' 'MPL-2.0')
depends=(
    'dnsjit'
    'glibc'
    'gnutls'
    'libnghttp2'
    'libngtcp2'
    'libuv'
    'python'
    'python-cycler'
    'python-jinja'
    'python-matplotlib'
    'python-toml'
    )
optdepends=(
    'wireshark-cli: needed by some PCAP pre-processing scripts'
)
makedepends=(
    'cmake'
    'git'
    )
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
source=("${pkgname%-git}::git+https://gitlab.nic.cz/knot/shotgun.git")
sha256sums=('SKIP')

pkgver() {
    cd "${pkgname%-git}"
    git describe --tags --long | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g'
}

build() {
    cmake -B build -S "${pkgname%-git}/replay/dnssim" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DUSE_SYSTEM_NGTCP2=ON \
        -Wno-dev
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build

    cd "${pkgname%-git}"
    install -d "${pkgdir}/usr/share/${pkgname%-git}/replay"
    cp -rt "${pkgdir}/usr/share/${pkgname%-git}" configs docs pcap tools replay.py
    install -m644 -t "${pkgdir}/usr/share/${pkgname%-git}/replay" replay/luaconfig.lua.j2
    install -m755 -t "${pkgdir}/usr/share/${pkgname%-git}/replay" replay/shotgun.lua
}
