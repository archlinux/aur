# Thanks: Forest Crossman <cyrozap at gmail dot com>
# Maintainer: Annoyedmilk <hello@annoyedmilk.ch>
# Contributor: ResRipper <resripper@connective.link>
# Contributor: Stephanie Wilde-Hobbs <gpg@stephanie.is>

# shellcheck disable=SC2034,SC2154,SC2148

pkgname=go-configure-sw-hub
_pkgver_major=6.56
_pkgver_minor=002
pkgver=$_pkgver_major.$_pkgver_minor

pkgrel=1
pkgdesc="Renesas/Dialog/Silego Go Configure software hub (greenpak designer)"
arch=('x86_64')
url="https://www.renesas.com/us/en/software-tool/go-configure-software-hub"
license=('LicenseRef-Go_Configure_Software_Hub_Software_Licensing_Agreement')
depends=(
    alsa-lib
    dbus
    desktop-file-utils
    expat
    fontconfig
    freetype2
    gcc-libs
    glib2
    graphviz
    hicolor-icon-theme
    krb5
    libcups
    libdrm
    libglvnd
    libxshmfence
    libx11
    libxcb
    libxcomposite
    libxdamage
    libxext
    libxfixes
    libxi
    libxkbcommon
    libxkbcommon-x11
    libxkbfile
    libxrandr
    libxrender
    libxtst
    nspr
    nss
    shared-mime-info
    systemd-libs
    xcb-util-cursor
    xcb-util-image
    xcb-util-keysyms
    xcb-util-renderutil
    xcb-util-wm
    zlib
)
makedepends=(patchelf)
conflicts=('greenpak-designer-dev' 'greenpak-designer')
replaces=('greenpak-designer-dev' 'greenpak-designer')
options=('!strip' '!debug')

source=("https://renesasweb-greenpak.s3.us-west-2.amazonaws.com/v${_pkgver_major}/go-configure-sw-hub-v${pkgver}-debian-13-amd64.deb")
b2sums=('711d5b4fd0f7c1b5b745b106558cb0be1cebdba133f9de8416281edd75ff837ac86e8a821986d00fbdbc630c59eed00cd77112db9155b46f546476c6701214c7')

package() {
    # Extract the package data
    tar -xf data.tar.xz -C "${pkgdir}"/

    # Install udev rules
    install -dm 755 "${pkgdir}/usr/lib/udev/rules.d"
    mv "${pkgdir}"/lib/udev/rules.d/* "${pkgdir}"/usr/lib/udev/rules.d
    rm -r "${pkgdir}"/lib

    # Move package to /opt
    install -dm 755 "${pkgdir}"/opt
    mv "${pkgdir}"/usr/local/"${pkgname}" "${pkgdir}"/opt/"${pkgname}"
    rm -r "${pkgdir}"/usr/local

    # Link launcher to /usr/bin
    rm "${pkgdir}"/usr/bin/*
    ln -s /opt/${pkgname}/bin/GPLauncher "${pkgdir}"/usr/bin/GPLauncher

    # Fix desktop launchers
    for _launcher in "${pkgdir}/usr/share/applications"/*.desktop; do
        sed -i -e "s!local/${pkgname}/!!g" "$_launcher"
    done

    # Install license file
    install -dm 755 "${pkgdir}/usr/share/licenses/${pkgname}"
    ln -s "/usr/share/doc/${pkgname}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/copyright"

    # GP5/GP6 are linked against the bundled graphviz 6 (lib/libgvc.so.6); point them
    # at Arch's graphviz. Sonames are read from the installed graphviz so a soname bump
    # only needs a rebuild, and the build fails loudly if the patch did not apply.
    local _gvc _cgraph _bin
    _gvc=$(readelf -d /usr/lib/libgvc.so | sed -n 's/.*(SONAME).*\[\(.*\)\]/\1/p')
    _cgraph=$(readelf -d /usr/lib/libcgraph.so | sed -n 's/.*(SONAME).*\[\(.*\)\]/\1/p')
    for _bin in GP5 GP6; do
        patchelf --replace-needed libgvc.so.6 "${_gvc}" \
                 --replace-needed libcgraph.so.6 "${_cgraph}" \
                 "${pkgdir}/opt/${pkgname}/bin/${_bin}"
        patchelf --print-needed "${pkgdir}/opt/${pkgname}/bin/${_bin}" | grep -qx "${_gvc}" \
            || { error "patchelf did not retarget ${_bin} to ${_gvc}"; return 1; }
    done
}
