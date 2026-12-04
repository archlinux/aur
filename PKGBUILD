# Maintainer: citrux
#
# AUR PKGBUILD for the VPN service and nmcli support: builds the tagged release
# ${pkgver} without the Plasma plugin, so it needs no Qt or KDE to build. The
# Plasma UI is the separate plasma-nm-vpn-plugin-xray package.
#
# Copy it into the AUR repo together with `makepkg --printsrcinfo > .SRCINFO`.
# packaging/arch/networkmanager-vpn-plugin-xray/PKGBUILD reuses everything here
# and only swaps the source for the local working tree.
#
# `xray` is satisfied by any package that provides it (xray, xray-bin, xray-git).

pkgname=networkmanager-vpn-plugin-xray
pkgver=0.1.0
pkgrel=2
pkgdesc="NetworkManager VPN plugin for Xray-core (VLESS/Reality/XTLS, Trojan) using Xray's native TUN"
arch=('x86_64')
url='https://github.com/pinecrew/networkmanager-xray'
license=('GPL-2.0-or-later')
depends=('libnm' 'json-glib' 'glib2' 'xray' 'nftables' 'iproute2')
makedepends=('git' 'pkgconf' 'cmake')
checkdepends=('xray' 'python')
optdepends=('v2ray-domain-list-community: geosite: entries in split-sites'
            'v2ray-geoip: geoip: entries in split-sites'
            'plasma-nm-vpn-plugin-xray: Plasma network applet and System Settings support')
_repo=networkmanager-xray
source=("${_repo}::git+${url}.git#tag=${pkgver}")
sha256sums=('SKIP')

build() {
    cmake -S "${_repo}" -B build \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBEXECDIR=lib \
        -DCMAKE_BUILD_TYPE=None \
        -DBUILD_PLASMA=OFF
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="${pkgdir}" cmake --install build --component core
}
