# Maintainer: marcomorosi06 <marcomorosi.dev@gmail.com>
pkgname=wifi-audio-streaming-desktop
pkgver=2.0.0
pkgrel=1
pkgdesc="Share your desktop audio in your LAN via WiFi"
arch=('x86_64')
url="https://github.com/marcomorosi06/WiFiAudioStreaming-Desktop"
license=('EUPL-1.2')
depends=('glibc' 'alsa-lib' 'libpulse' 'fontconfig' 'libglvnd' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst')
# The binaries of the release, unchanged: it is reproducible.
options=('!strip' '!debug')
source=("${url}/releases/download/v${pkgver}/WiFi-Audio-Streaming-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('90951176855f782d40ec07b194d720a6744827948846fc99ce6bd76abed10f74')

package() {
    mkdir -p "${pkgdir}/opt/${pkgname}"
    mkdir -p "${pkgdir}/usr/bin"

    # The tarball extracts straight to "WiFi Audio Streaming/"
    cp -r "${srcdir}/WiFi Audio Streaming" "${pkgdir}/opt/${pkgname}/"

    # GUI launcher
    ln -s "/opt/${pkgname}/WiFi Audio Streaming/bin/WiFi Audio Streaming" "${pkgdir}/usr/bin/${pkgname}"

    # wfas CLI: same binary, invoked with a command (server, client, pair, config, ...)
    ln -s "/opt/${pkgname}/WiFi Audio Streaming/bin/WiFi Audio Streaming" "${pkgdir}/usr/bin/wfas"

    install -Dm644 "${srcdir}/WiFi Audio Streaming/lib/WiFi Audio Streaming.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"

    mkdir -p "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/${pkgname}.desktop" << DESKTOP
[Desktop Entry]
Name=WiFi Audio Streaming
Exec=${pkgname}
Icon=${pkgname}
Type=Application
Categories=AudioVideo;Audio;
StartupWMClass=MainKt
DESKTOP
}
