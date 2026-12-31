# nimbra-bin
# depends: DT_NEEDED union of installed ELFs (main binary + bundled usr/lib/nimbra WPE runtime, RUNPATH $ORIGIN/../lib/nimbra) minus bundled sonames, plus by-name libEGL/libwayland-client/libwayland-egl, xdg-open fallback (xdg-utils) and /usr/bin/bwrap + /usr/bin/xdg-dbus-proxy sandbox helpers, from nimbra 0.1.93 deb, resolved against core+extra 2026-12-31; license from payload copyright/metainfo (GPL-3.0-or-later)
pkgname=nimbra-bin
pkgver=0.1.93
pkgrel=1
pkgdesc="A calm, fast email client"
arch=('x86_64')
url="https://nimbra.me"
license=('GPL-3.0-or-later')
depends=('at-spi2-core'
         'bubblewrap'
         'ca-certificates-mozilla>=3.131.1'
         'expat'
         'fontconfig'
         'freetype2'
         'glib2'
         'harfbuzz'
         'lcms2'
         'libdrm'
         'libepoxy'
         'libgcc'
         'libgcrypt'
         'libglvnd'
         'libpng'
         'libseccomp'
         'libsoup3'
         'libstdc++'
         'libtasn1'
         'libwebp'
         'libxcb'
         'libxkbcommon'
         'libxkbcommon-x11'
         'mesa'
         'openssl-3'
         'sqlite'
         'wayland'
         'xdg-dbus-proxy'
         'xdg-utils'
         'xz'
         'zlib')
provides=('nimbra')
conflicts=('nimbra')
optdepends=('geoclue: org.freedesktop.GeoClue2 geolocation service for WebKit location requests'
            'gnome-shell-extension-appindicator: org.kde.StatusNotifierItem tray host on GNOME'
            'packagekit: org.freedesktop.PackageKit in-app system update checks'
            'power-profiles-daemon: org.freedesktop.UPower.PowerProfiles power-mode awareness'
            'rtkit: org.freedesktop.RealtimeKit1 real-time thread priority service for WebKit'
            'plasma-desktop: org.kde.StatusNotifierItem tray host on KDE Plasma'
            'waybar: org.kde.StatusNotifierItem tray host on wlroots compositors'
            'gnome-keyring: org.freedesktop.secrets credential storage'
            'kwallet: KDE Secret Service provider for credential storage'
            'xdg-desktop-portal: org.freedesktop.portal.FileChooser file dialogs and settings portal'
            'xdg-desktop-portal-gtk: FileChooser and settings backend on GTK desktops'
            'xdg-desktop-portal-kde: FileChooser backend on KDE Plasma'
            'xdg-desktop-portal-gnome: FileChooser and settings backend on GNOME'
            'dunst: org.freedesktop.Notifications mail alerts'
            'networkmanager: network state change notifications'
            'hunspell-en_us: English (US) dictionary for the WebKit enchant hunspell spellchecker')
options=('!strip' '!debug')
makedepends=('xz'
             'zstd')
source=("nimbra_${pkgver}_amd64.deb::https://github.com/nimbra-mail/desktop/releases/download/v${pkgver}/nimbra_${pkgver}_amd64.deb")
sha256sums=('e547f7ebab0be9527c16c4398a91861a7868379614141c49949bafe6d2500114')
prepare() {
    local deb="${srcdir}/nimbra_${pkgver}_amd64.deb"
    rm -rf "${srcdir}/extract"
    mkdir -p "${srcdir}/extract"
    ar x --output "${srcdir}/extract" "$deb"
    for c in "${srcdir}/extract"/control.tar.*; do tar -xf "$c" -C "${srcdir}/extract"; done
    for c in "${srcdir}/extract"/data.tar.*; do tar -xf "$c" -C "${srcdir}/extract"; done

    shipped=$(sed -n 's/^Version:[[:space:]]*//p' "${srcdir}/extract/control" | head -n 1)
    if [ "$shipped" != "$pkgver" ]; then
        printf 'payload is version %s, pkgver is %s\n' "${shipped:-unknown}" "$pkgver" >&2
        return 1
    fi
    if [ ! -x "${srcdir}/extract/usr/bin/nimbra" ]; then
        printf 'payload has no executable usr/bin/nimbra\n' >&2
        return 1
    fi
    if [ ! -x "${srcdir}/extract/usr/bin/nimbra-mcp" ]; then
        printf 'payload has no executable usr/bin/nimbra-mcp\n' >&2
        return 1
    fi
    #bundled-wpe:binary-links-libWPEWebKit-from-usr/lib/nimbra-via-runpath
    if [ ! -e "${srcdir}/extract/usr/lib/nimbra/libWPEWebKit-2.0.so.1" ]; then
        printf 'payload has no bundled WPE runtime the binary RUNPATH expects\n' >&2
        return 1
    fi
}
package() {
    install -Dm755 "${srcdir}/extract/usr/bin/nimbra" "${pkgdir}/usr/bin/nimbra"
    install -Dm755 "${srcdir}/extract/usr/bin/nimbra-mcp" "${pkgdir}/usr/bin/nimbra-mcp"
    install -dm755 "${pkgdir}/usr/lib/nimbra"
    cp -a "${srcdir}/extract/usr/lib/nimbra/." "${pkgdir}/usr/lib/nimbra/"

    install -dm755 "${pkgdir}/usr/share/applications" "${pkgdir}/usr/share/icons" \
        "${pkgdir}/usr/share/metainfo" "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 "${srcdir}/extract/usr/share/applications/com.riangle.nimbra.desktop" \
        "${pkgdir}/usr/share/applications/com.riangle.nimbra.desktop"
    cp -a "${srcdir}/extract/usr/share/icons/hicolor" "${pkgdir}/usr/share/icons/"
    install -Dm644 "${srcdir}/extract/usr/share/metainfo/com.riangle.nimbra.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/com.riangle.nimbra.metainfo.xml"
    install -Dm644 "${srcdir}/extract/usr/share/doc/nimbra/copyright" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
