# Maintainer: delta-whiplash <delta@delta-net.ovh>

pkgname=compass-browser-bin
pkgver=20261224.0134
pkgrel=3
pkgdesc="Open-source Arc alternative built on Chromium: spaces, pinned tabs and account-free sync (prebuilt)"
arch=('x86_64')
url="https://compassbrowser.org"
license=('BSD-3-Clause')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'fontconfig'
         'freetype2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'libdrm' 'libpulse'
         'libva' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext'
         'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango'
         'systemd-libs' 'util-linux-libs' 'xdg-utils')
optdepends=('libsecret: password storage via the Secret Service D-Bus API'
            'pciutils: GPU information for chrome://gpu'
            'pipewire: WebRTC desktop sharing under Wayland')
provides=('compass-browser')
conflicts=('compass-browser')
options=('!strip')

source=(
    "Compass-${pkgver}-linux-x64.tar.xz::https://github.com/Compass-Browser/Compass/releases/download/v${pkgver}/Compass-${pkgver}-linux-x64.tar.xz"
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/Compass-Browser/Compass/main/LICENSE"
)
sha256sums=('129a11dcbe1209a1bf4b4a7564d13b5b6d968d43cf49eae80b9e24b37aa59445'
            '1f131ef0b54360dddad4bad4e9b3e6715c7fe4e93b27720a09136df95c3113a1')

package() {
    _src="${srcdir}/Compass-${pkgver}-linux-x64"

    # ---- Application tree ---------------------------------------
    install -dm755 "${pkgdir}/opt/compass-browser"
    cp -a "${_src}/." "${pkgdir}/opt/compass-browser/"

    # Chromium sandbox helper: setuid root, as upstream requires where
    # user namespaces are restricted (tarball ships it unprivileged).
    chmod 4755 "${pkgdir}/opt/compass-browser/chrome-sandbox"

    # ---- Launcher in PATH ----------------------------------------
    # Compass defaults to the X11 ozone platform; under a Wayland
    # compositor that means XWayland, whose 1.0 rendering gets upscaled
    # (blurry/pixelated) at fractional scales. Prefer native Wayland
    # when available, unless the user already picked a platform.
    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/compass" <<'EOF'
#!/bin/sh
case " $* " in
    *" --ozone-platform="*) ;;
    *) [ -n "$WAYLAND_DISPLAY" ] && set -- --ozone-platform=wayland "$@" ;;
esac
exec /opt/compass-browser/compass "$@"
EOF
    chmod 755 "${pkgdir}/usr/bin/compass"

    # ---- .desktop file ------------------------------------------
    install -Dm644 "${_src}/compass.desktop" \
        "${pkgdir}/usr/share/applications/compass.desktop"
    sed -i 's|^Icon=compass$|Icon=compass-browser|' \
        "${pkgdir}/usr/share/applications/compass.desktop"

    # ---- Icons ---------------------------------------------------
    # Named compass-browser, not compass: the generic "compass" icon
    # name collides with navigation/drafting compass icons shipped by
    # icon themes (Amy, Kora, ...), which launchers then display
    # instead of the Compass Browser logo.
    for _s in 16 24 32 48 64 128 256; do
        install -Dm644 "${_src}/product_logo_${_s}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/compass-browser.png"
    done

    # ---- License -------------------------------------------------
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
