# Maintainer: citrux
#
# AUR PKGBUILD: builds the tagged release ${pkgver}. Copy it into the AUR repo
# together with `makepkg --printsrcinfo > .SRCINFO`. packaging/arch/PKGBUILD
# reuses everything here and only swaps the source for the local working tree.
#
# Split package:
#   networkmanager-vpn-plugin-xray  NM service + libnm import plugin (nmcli)
#   plasma-nm-vpn-plugin-xray       Plasma UI plugin (applet, System Settings)
#
# plasma-nm installs no headers for its private editor library, so the Plasma
# plugin builds against the plasma-nm source of the version installed and must
# be rebuilt whenever plasma-nm moves to a new series (bump _plasmanmver,
# its checksum and pkgrel).

pkgbase=networkmanager-vpn-plugin-xray
pkgname=(networkmanager-vpn-plugin-xray plasma-nm-vpn-plugin-xray)
pkgver=0.1.0
pkgrel=1
_plasmanmver=6.8.3
arch=('x86_64')
url='https://github.com/pinecrew/networkmanager-xray'
license=('GPL-2.0-or-later')
makedepends=('git' 'pkgconf' 'cmake' 'extra-cmake-modules' 'libnm' 'json-glib'
             "plasma-nm=${_plasmanmver}" 'networkmanager-qt' 'kcoreaddons' 'ki18n' 'kwidgetsaddons' 'kservice' 'kcolorscheme')
checkdepends=('xray' 'python')
source=("${pkgbase}::git+${url}.git#tag=${pkgver}"
        "https://download.kde.org/stable/plasma/${_plasmanmver}/plasma-nm-${_plasmanmver}.tar.xz")
sha256sums=('SKIP'
            'dd5e6e01efde63220110401f713165c77433ad7fb78664e3c94dc36bb4011554')

build() {
    cmake -S "${pkgbase}" -B build \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBEXECDIR=lib \
        -DCMAKE_BUILD_TYPE=None \
        -DPLASMA_NM_SOURCE_DIR="${srcdir}/plasma-nm-${_plasmanmver}"
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package_networkmanager-vpn-plugin-xray() {
    pkgdesc="NetworkManager VPN plugin for Xray-core (VLESS/Reality/XTLS, Trojan) using Xray's native TUN"
    depends=('libnm' 'json-glib' 'glib2' 'xray' 'nftables' 'iproute2')
    optdepends=('v2ray-domain-list-community: geosite: entries in split-sites'
                'v2ray-geoip: geoip: entries in split-sites'
                'plasma-nm-vpn-plugin-xray: Plasma network applet and System Settings support')

    DESTDIR="${pkgdir}" cmake --install build --component core
}

package_plasma-nm-vpn-plugin-xray() {
    pkgdesc="Plasma network management UI plugin for Xray VPN connections"
    depends=("networkmanager-vpn-plugin-xray=${pkgver}"
             "plasma-nm>=${_plasmanmver}" "plasma-nm<${_plasmanmver%.*}.99"
             'networkmanager-qt' 'kcoreaddons' 'ki18n' 'kwidgetsaddons' 'kservice' 'kcolorscheme' 'qt6-base' 'libnm' 'json-glib')
    license=('GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL')

    DESTDIR="${pkgdir}" cmake --install build --component plasma
    install -Dm644 "${srcdir}/${pkgbase}/plasma/LICENSES/LicenseRef-KDE-Accepted-GPL.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LicenseRef-KDE-Accepted-GPL.txt"
}
