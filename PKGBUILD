# Maintainer: Kingkor Roy Tirtho <krtirho@gmail.com>
pkgname=spotube-bin
pkgver=6.1.0
pkgrel=1
pkgdesc="Open source, plugin powered music streaming client"
arch=(x86_64 aarch64)
url="https://spotube.org"
license=('AGPL-3.0-or-later')
# libvlc + plugins for playback (FFmpeg demux/decode, GnuTLS for HTTPS streams, PulseAudio/PipeWire output),
# WebKitGTK 4.1 for the webview, and the X11/GL/ALSA libraries the AWT/Skiko natives link
depends=(
  'libvlc' 'vlc-plugins-base' 'vlc-plugin-ffmpeg' 'vlc-plugin-gnutls' 'vlc-plugin-pulse'
  'webkit2gtk-4.1' 'gtk3' 'glib2' 'dbus' 'alsa-lib' 'libglvnd' 'fontconfig' 'freetype2'
  'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst' 'zlib'
)
provides=('spotube')
conflicts=('spotube')
options=('!strip' '!debug')
source_x86_64=("https://github.com/team-spotube/spotube/releases/download/v${pkgver}/spotube-linux-${pkgver}-x86_64.tar.xz")
source_aarch64=("https://github.com/team-spotube/spotube/releases/download/v${pkgver}/spotube-linux-${pkgver}-aarch64.tar.xz")
sha256sums_x86_64=('29441ff459b3e7260a26ea2f8a725aa92f4a9c5ddd2f4d4207c65a988cde795f')
sha256sums_aarch64=('f59e233ee915e985c8788a48532f9a731f3d3c18bbe5067a4f3fbfc4b41afe48')

package() {
  cd "spotube-linux-${pkgver}-${CARCH}"

  install -dm755 "${pkgdir}/opt" "${pkgdir}/usr/bin" "${pkgdir}/usr/share"
  cp -a app "${pkgdir}/opt/spotube"
  cp -a share/. "${pkgdir}/usr/share/"
  ln -s /opt/spotube/spotube "${pkgdir}/usr/bin/spotube"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
