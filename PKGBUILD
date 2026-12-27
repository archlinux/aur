# openchamber-desktop-bin
# depends: DT_NEEDED union + by-name loads (libsecret-1.so.0, libnotify.so.4, libEGL.so.1, libGL.so.1, libfontconfig.so.1, xdg-open) + system /etc/ssl trust from OpenChamber 2.12.1 amd64 deb, resolved against core+extra 2026-12-27
pkgname=openchamber-desktop-bin
pkgver=2.12.1
pkgrel=2
pkgdesc="Agentic Development Environment based on OpenCode AI agent"
arch=('x86_64')
url="https://openchamber.dev"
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
         'xdg-utils')
conflicts=('openchamber-bin'
           'openchamber-desktop'
           'openchamber-desktop-appimage'
           'openchamber-desktop-git')
optdepends=('dunst: org.freedesktop.Notifications daemon for sessions without one'
            'geoclue: Location portal backend service for geolocation requests (org.freedesktop.portal.Location)'
            'gnome-keyring: org.freedesktop.secrets credential storage'
            'gnome-shell-extension-appindicator: org.kde.StatusNotifierItem tray host on GNOME'
            'intel-media-driver: Intel VA-API driver (iHD_drv_video.so) for hardware video decode on Broadwell and newer'
            'kwallet: org.freedesktop.secrets KDE Secret Service provider'
            'libva: VA-API frontend for Chromium hardware video decode (libva.so.2, libva-drm.so.2)'
            'libva-intel-driver: legacy Intel VA-API driver (i965_drv_video.so) for hardware video decode on Haswell and older'
            'libva-nvidia-driver: VA-API frontend for NVIDIA NVDEC (nvidia_drv_video.so) on NVIDIA GPUs'
            'networkmanager: org.freedesktop.NetworkManager network state notifications'
            'pipewire: media server for audio playback and voice capture (libpipewire and libpulse clients)'
            'pipewire-alsa: ALSA client bridge to the PipeWire audio server for voice and audio devices'
            'pipewire-pulse: PulseAudio-compatible server for the libpulse audio client'
            'plasma-desktop: org.kde.StatusNotifierItem tray host on KDE Plasma'
            'power-profiles-daemon: power mode source for the portal PowerProfileMonitor interface'
            'speech-dispatcher: speech synthesis daemon for read-aloud text-to-speech (libspeechd)'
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
makedepends=('patchelf'
             'xz'
             'zstd')
source=("OpenChamber-${pkgver}-linux-amd64.deb::https://github.com/openchamber/openchamber/releases/download/v${pkgver}/OpenChamber-${pkgver}-linux-amd64.deb"
        "LICENSE::https://raw.githubusercontent.com/openchamber/openchamber/v${pkgver}/LICENSE")
sha256sums=('8eed353f784d8965f3da110656c345ae34ef514ab2d5fcd2d8c347efce4e2463'
            '1f6e869a3feff6b4eb07907afc89176562b1f4324389f163d9fd94f09864b44e')
prepare() {
    local deb="${srcdir}/OpenChamber-${pkgver}-linux-amd64.deb"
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
    if [ ! -x "${srcdir}/extract/opt/OpenChamber/openchamber" ]; then
        printf 'payload has no executable opt/OpenChamber/openchamber\n' >&2
        return 1
    fi

    find "${srcdir}/extract/opt/OpenChamber/resources/app.asar.unpacked" -type f \
        \( -name '*.node' -o -name '*.so' \) \
        -exec patchelf --set-rpath '$ORIGIN' {} +
}
package() {
    install -dm755 "${pkgdir}/opt/${pkgname}"
    cp -a "${srcdir}/extract/opt/OpenChamber/." "${pkgdir}/opt/${pkgname}/"
    rm -f "${pkgdir}/opt/${pkgname}/chrome-sandbox" \
          "${pkgdir}/opt/${pkgname}/resources/package-type" \
          "${pkgdir}/opt/${pkgname}/resources/app-update.yml" \
          "${pkgdir}/opt/${pkgname}/resources/apparmor-profile"

    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/openchamber-desktop" <<'WRAPPER_EOF'
#!/bin/sh
exec /opt/openchamber-desktop-bin/openchamber "$@"
WRAPPER_EOF
    chmod 755 "${pkgdir}/usr/bin/openchamber-desktop"

    install -Dm644 "${srcdir}/extract/usr/share/applications/openchamber.desktop" \
        "${pkgdir}/usr/share/applications/openchamber-desktop.desktop"
    sed -i \
        -e 's|^Exec=.*|Exec=openchamber-desktop %U|' \
        -e 's|^Comment=.*|Comment=Agentic Development Environment based on OpenCode AI agent|' \
        -e '/^Exec=/a MimeType=x-scheme-handler/openchamber;' \
        "${pkgdir}/usr/share/applications/openchamber-desktop.desktop"

    install -Dm644 "${srcdir}/extract/usr/share/icons/hicolor/512x512/apps/openchamber.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/openchamber.png"
    install -Dm644 "${srcdir}/extract/usr/share/icons/hicolor/512x512/apps/openchamber.png" \
        "${pkgdir}/usr/share/pixmaps/openchamber.png"

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
