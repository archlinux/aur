# Maintainer: Kingkor Roy Tirtho <krtirho@gmail.com>
pkgname=spotube-bin
pkgver=6.3.0
pkgrel=1
pkgdesc="Open source, plugin powered music streaming client"
arch=(x86_64 aarch64)
url="https://spotube.org"
license=('AGPL-3.0-or-later')
# WebKitGTK 4.1 for the webview, and the X11/GL/ALSA libraries the AWT/Skiko natives link
# (audio decoding is done in-process by the Rust engine)
depends=(
  'webkit2gtk-4.1' 'gtk3' 'glib2' 'dbus' 'alsa-lib' 'libglvnd' 'fontconfig' 'freetype2'
  'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst' 'zlib'
)
provides=('spotube')
conflicts=('spotube')
options=('!strip' '!debug')
source_x86_64=("https://github.com/team-spotube/spotube/releases/download/v${pkgver}/spotube-linux-${pkgver}-x86_64.tar.xz")
source_aarch64=("https://github.com/team-spotube/spotube/releases/download/v${pkgver}/spotube-linux-${pkgver}-aarch64.tar.xz")
sha256sums_x86_64=('c6edd64a9b37b7a14b72c3b96e9dd588ec51726705238bc77af84b168530e39f')
sha256sums_aarch64=('d100fc2362ee2c49a381b64bb0192bb0109936e2ce1a3ec11f04f2a14fc679d2')

package() {
  cd "spotube-linux-${pkgver}-${CARCH}"

  install -dm755 "${pkgdir}/opt" "${pkgdir}/usr/bin" "${pkgdir}/usr/share"
  cp -a app "${pkgdir}/opt/spotube"
  cp -a share/. "${pkgdir}/usr/share/"
  ln -s /opt/spotube/spotube "${pkgdir}/usr/bin/spotube"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
