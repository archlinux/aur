# hermes-conduit-desktop
# depends: DT_NEEDED union + by-name loads (libsecret-1.so.0, libnotify.so.4, libEGL.so.1, libGL.so.1, libfontconfig.so.1, xdg-open) + /etc/ssl/certs trust from Conduit 1.2.5 amd64 deb, resolved against core+extra 2026-12-26
pkgname=hermes-conduit-desktop
pkgver=1.2.5
pkgrel=4
pkgdesc="Desktop client for Hermes Agent"
arch=('x86_64')
url="https://hermesconduit.app/desktop/"
license=('MIT')
depends=('alsa-lib'
         'at-spi2-core'
         'ca-certificates-mozilla>=3.131.1'
         'cairo'
         'dbus'
         'expat'
         'fontconfig'
         'glib2'
         'gtk3'
         'hicolor-icon-theme'
         'libcups'
         'libgcc'
         'libglvnd'
         'libnotify'
         'libsecret'
         'libx11'
         'libxcb'
         'libxcomposite'
         'libxdamage'
         'libxext'
         'libxfixes'
         'libxkbcommon'
         'libxrandr'
         'mesa'
         'nspr'
         'nss'
         'pango'
         'systemd-libs'
         'xdg-utils')
conflicts=('hermes-conduit-desktop-bin')
optdepends=('dunst: org.freedesktop.Notifications daemon for sessions without one'
            'gnome-keyring: org.freedesktop.secrets credential storage'
            'gnome-shell-extension-appindicator: org.kde.StatusNotifierItem tray host on GNOME'
            'intel-media-driver: Intel VA-API driver (iHD_drv_video.so) for hardware video decode on Broadwell and newer'
            'kwallet: org.freedesktop.secrets KDE Secret Service provider'
            'libva: VA-API frontend for Chromium hardware video decode (libva.so.2, libva-drm.so.2)'
            'libva-intel-driver: legacy Intel VA-API driver (i965_drv_video.so) for hardware video decode on Haswell and older'
            'libva-nvidia-driver: VA-API frontend for NVIDIA NVDEC (nvidia_drv_video.so) on NVIDIA GPUs'
            'networkmanager: org.freedesktop.NetworkManager network state notifications'
            'pipewire: media server for audio playback and microphone capture (libpipewire and libpulse clients)'
            'pipewire-alsa: ALSA client bridge to the PipeWire audio server for voice and audio devices'
            'pipewire-pulse: PulseAudio-compatible server for the libpulse audio client'
            'plasma-desktop: org.kde.StatusNotifierItem tray host on KDE Plasma'
            'power-profiles-daemon: power mode source for the portal PowerProfileMonitor interface'
            'speech-dispatcher: speech synthesis daemon for Conduit computer voice text-to-speech (window.speechSynthesis)'
            'upower: org.freedesktop.UPower battery status and power-save state'
            'waybar: org.kde.StatusNotifierItem tray host on wlroots compositors'
            'wireplumber: PipeWire session and policy manager for voice and audio devices'
            'xdg-desktop-portal: org.freedesktop.portal.FileChooser file dialogs, screen cast and settings'
            'xdg-desktop-portal-gtk: FileChooser portal backend on GTK desktops'
            'xdg-desktop-portal-kde: FileChooser and ScreenCast portal backend on KDE Plasma'
            'xdg-desktop-portal-gnome: FileChooser and ScreenCast portal backend on GNOME'
            'xdg-desktop-portal-hyprland: GlobalShortcuts portal backend on Hyprland'
            'xdg-desktop-portal-wlr: ScreenCast portal backend on wlroots compositors')
options=('!strip' '!debug')
makedepends=('xz'
             'zstd')
source=("Conduit-linux-amd64-${pkgver}.deb::https://github.com/kaishi00/hermes-conduit-desktop/releases/download/v${pkgver}/Conduit-linux-amd64.deb"
        "LICENSE::https://raw.githubusercontent.com/kaishi00/hermes-conduit-desktop/v${pkgver}/LICENSE")
sha256sums=('5e063716440aa15e2f11be0577966c0472afd65d1f077c06628894121227bc00'
            'a79909e43affaf08d52a35ea44dfb52ee23fff5281eb241d2c97fca23bc5b91b')
prepare() {
    local deb="${srcdir}/Conduit-linux-amd64-${pkgver}.deb"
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
    if [ "$(find "${srcdir}/extract/usr/share/applications" -maxdepth 1 -name '*.desktop' | wc -l)" != "1" ]; then
        printf 'payload must ship exactly one desktop entry\n' >&2
        find "${srcdir}/extract/usr/share/applications" -maxdepth 1 -name '*.desktop' >&2
        return 1
    fi
    if ! find "${srcdir}/extract/opt" -mindepth 2 -maxdepth 2 -type f \
        \( -name 'conduit-desktop' -o -name 'Conduit' -o -name 'conduit' \) -perm /111 \
        | grep -q .; then
        printf 'payload has no executable opt/*/conduit-desktop (or Conduit/conduit)\n' >&2
        find "${srcdir}/extract/opt" -mindepth 2 -maxdepth 2 -type f >&2
        return 1
    fi
    if ! find "${srcdir}/extract/usr/share/icons/hicolor" -type f -path '*/apps/*.png' | grep -q .; then
        printf 'payload ships no hicolor png icon\n' >&2
        return 1
    fi
}
package() {
    local appdir exe desktop icon iconsize
    appdir=$(find "${srcdir}/extract/opt" -mindepth 1 -maxdepth 1 -type d | sort | head -n 1)
    [ -n "$appdir" ] || { printf 'no app directory under extract/opt\n' >&2; return 1; }
    for n in conduit-desktop Conduit conduit; do
        if [ -x "${appdir}/${n}" ]; then exe="${appdir}/${n}"; break; fi
    done
    [ -n "$exe" ] || { printf 'no conduit-desktop executable in %s\n' "$appdir" >&2; return 1; }

    install -dm755 "${pkgdir}/opt/${pkgname}"
    cp -a "${appdir}/." "${pkgdir}/opt/${pkgname}/"
    rm -f "${pkgdir}/opt/${pkgname}/chrome-sandbox" \
          "${pkgdir}/opt/${pkgname}/resources/package-type" \
          "${pkgdir}/opt/${pkgname}/resources/app-update.yml" \
          "${pkgdir}/opt/${pkgname}/resources/apparmor-profile"

    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/hermes-conduit-desktop" <<WRAPPER_EOF
#!/bin/sh
exec /opt/${pkgname}/$(basename "$exe") "\$@"
WRAPPER_EOF
    chmod 755 "${pkgdir}/usr/bin/hermes-conduit-desktop"

    desktop=$(find "${srcdir}/extract/usr/share/applications" -maxdepth 1 -name '*.desktop' | sort | head -n 1)
    install -Dm644 "$desktop" "${pkgdir}/usr/share/applications/$(basename "$desktop")"
    sed -i \
        -e 's|^Exec=.*|Exec=hermes-conduit-desktop %U|' \
        -e 's|^Icon=.*|Icon=hermes-conduit-desktop|' \
        "${pkgdir}/usr/share/applications/$(basename "$desktop")"

    icon=$(find "${srcdir}/extract/usr/share/icons/hicolor" -type f -path '*/512x512/apps/*.png' | sort | head -n 1)
    [ -n "$icon" ] || icon=$(find "${srcdir}/extract/usr/share/icons/hicolor" -type f -path '*/apps/*.png' | sort | head -n 1)
    iconsize=$(basename "$(dirname "$(dirname "$icon")")")
    install -Dm644 "$icon" "${pkgdir}/usr/share/icons/hicolor/${iconsize}/apps/hermes-conduit-desktop.png"
    install -Dm644 "$icon" "${pkgdir}/usr/share/pixmaps/hermes-conduit-desktop.png"

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
