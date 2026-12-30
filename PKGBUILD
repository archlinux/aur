# freebuff-desktop-bin
# depends: DT_NEEDED union + by-name loads (libsecret-1.so.0, libnotify.so.4, libEGL.so.1, libGL.so.1, libfontconfig.so.1, xdg-open) + system curl HTTPS trust from Freebuff 0.0.213 amd64 deb, resolved against core+extra 2026-12-26
pkgname=freebuff-desktop-bin
pkgver=0.0.213
pkgrel=4
pkgdesc="Desktop app for the Freebuff coding agent"
arch=('x86_64')
url="https://freebuff.com"
license=('MIT')
depends=('alsa-lib'
         'at-spi2-core'
         'ca-certificates-mozilla>=3.131.1'
         'cairo'
         'curl'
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
         'libstdc++'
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
         'xdg-utils'
         'zlib')
optdepends=('bubblewrap: /usr/bin/bwrap sandbox for sponsored agent tasks on Linux'
            'dunst: notification daemon for sessions without one'
            'geoclue: Location portal backend service for geolocation requests (org.freedesktop.portal.Location)'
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
            'speech-dispatcher: speech synthesis daemon for read-aloud text-to-speech (window.speechSynthesis)'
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
source=("Freebuff-${pkgver}-linux-amd64.deb::https://github.com/CodebuffAI/codebuff-community/releases/download/freebuff-desktop-v${pkgver}/Freebuff-${pkgver}-linux-amd64.deb"
        "LICENSE::https://raw.githubusercontent.com/CodebuffAI/codebuff-community/freebuff-desktop-v${pkgver}/LICENSE")
sha256sums=('03399ee8ed3ad0016f1f27867db383db19dfd22e489bc7e071ce5b6d1d92bd4c'
            'afa36c5fdd18bfbceb572158b94604e0c9e358da7f349d00777ee47b5ca139c3')
prepare() {
    local deb="${srcdir}/Freebuff-${pkgver}-linux-amd64.deb"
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
    if [ ! -x "${srcdir}/extract/opt/Freebuff/freebuff" ]; then
        printf 'payload has no executable opt/Freebuff/freebuff\n' >&2
        return 1
    fi
}
package() {
    install -dm755 "${pkgdir}/opt/${pkgname}"
    cp -a "${srcdir}/extract/opt/Freebuff/." "${pkgdir}/opt/${pkgname}/"
    rm -f "${pkgdir}/opt/${pkgname}/chrome-sandbox" \
          "${pkgdir}/opt/${pkgname}/resources/package-type" \
          "${pkgdir}/opt/${pkgname}/resources/app-update.yml"

    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/freebuff-desktop" <<'WRAPPER_EOF'
#!/bin/sh
exec /opt/freebuff-desktop-bin/freebuff "$@"
WRAPPER_EOF
    chmod 755 "${pkgdir}/usr/bin/freebuff-desktop"

    install -Dm644 "${srcdir}/extract/usr/share/applications/freebuff.desktop" \
        "${pkgdir}/usr/share/applications/freebuff-desktop.desktop"
    sed -i \
        -e 's|^Exec=.*|Exec=freebuff-desktop %U|' \
        -e 's|^Comment=.*|Comment=Desktop app for the Freebuff coding agent|' \
        "${pkgdir}/usr/share/applications/freebuff-desktop.desktop"

    install -Dm644 "${srcdir}/extract/usr/share/icons/hicolor/512x512/apps/freebuff.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/freebuff.png"
    install -Dm644 "${srcdir}/extract/usr/share/icons/hicolor/512x512/apps/freebuff.png" \
        "${pkgdir}/usr/share/pixmaps/freebuff.png"

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
