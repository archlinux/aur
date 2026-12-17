# Maintainer: citrux
#
# AUR PKGBUILD for the Plasma UI plugin: builds only plasma/ from the tagged
# release ${pkgver} (-DBUILD_CORE=OFF); the service comes from the
# networkmanager-vpn-plugin-xray package. Both packages share only the vpn.data
# format, so the plugin requires the format version (_dataver, the same number
# as in the service PKGBUILD) rather than the exact service version: AUR helpers
# upgrade the service in a transaction of its own, which an exact version would
# block while the older plugin is installed.
#
# plasma-nm installs no headers for its private editor library, so the plugin
# builds against the plasma-nm source of the version installed and must be
# rebuilt whenever plasma-nm moves to a new series (bump _plasmanmver, its
# checksum and pkgrel; the service package stays as it is).
#
# Copy it into the AUR repo together with `makepkg --printsrcinfo > .SRCINFO`.
# packaging/arch/plasma-nm-vpn-plugin-xray/PKGBUILD reuses everything here and
# only swaps the project source for the local working tree.

pkgname=plasma-nm-vpn-plugin-xray
pkgver=0.1.2
pkgrel=2
_plasmanmver=6.8.3
_dataver=1
pkgdesc="Plasma network management UI plugin for Xray VPN connections"
arch=('x86_64')
url='https://github.com/pinecrew/networkmanager-xray'
license=('GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL')
depends=('networkmanager-vpn-plugin-xray' "networkmanager-vpn-plugin-xray-data=${_dataver}"
         "plasma-nm>=${_plasmanmver}" "plasma-nm<${_plasmanmver%.*}.99"
         'networkmanager-qt' 'kcoreaddons' 'ki18n' 'kwidgetsaddons' 'kservice' 'kcolorscheme'
         'qt6-base' 'libnm' 'json-glib' 'glib2')
makedepends=('git' 'pkgconf' 'cmake' 'extra-cmake-modules')
_repo=networkmanager-xray
# The project source must stay first: the local PKGBUILD replaces it.
source=("${_repo}::git+${url}.git#tag=${pkgver}"
        "https://download.kde.org/stable/plasma/${_plasmanmver}/plasma-nm-${_plasmanmver}.tar.xz")
sha256sums=('SKIP'
            'dd5e6e01efde63220110401f713165c77433ad7fb78664e3c94dc36bb4011554')

build() {
    cmake -S "${_repo}" -B build \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_BUILD_TYPE=None \
        -DBUILD_CORE=OFF \
        -DPLASMA_NM_SOURCE_DIR="${srcdir}/plasma-nm-${_plasmanmver}"
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="${pkgdir}" cmake --install build --component plasma
    install -Dm644 "${srcdir}/${_repo}/plasma/LICENSES/LicenseRef-KDE-Accepted-GPL.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LicenseRef-KDE-Accepted-GPL.txt"
}
