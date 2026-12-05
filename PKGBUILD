# Maintainer: SkyfaR
# Contributor: biolend83 <258010694+biolend83@users.noreply.github.com>
pkgname=tubehaus-bin
pkgver=2.6.0
pkgrel=2
pkgdesc="Private YouTube client with no Google account, no ads and no tracking"
arch=('x86_64' 'aarch64')
url="https://github.com/biolend83/tubehaus"
license=('GPL-3.0-only')
depends=('mpv' 'alsa-lib' 'fontconfig' 'freetype2' 'libglvnd' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst' 'xdg-utils')
provides=('tubehaus')
conflicts=('tubehaus')
options=('!strip')
source_x86_64=("TubeHaus-${pkgver}-linux-amd64.deb::https://github.com/biolend83/tubehaus/releases/download/app-v${pkgver}/TubeHaus-${pkgver}-linux-amd64.deb")
source_aarch64=("TubeHaus-${pkgver}-linux-arm64.deb::https://github.com/biolend83/tubehaus/releases/download/app-v${pkgver}/TubeHaus-${pkgver}-linux-arm64.deb")
sha256sums_x86_64=('57ca82df6e2828129030899d8297e62d1991d2dda7396a1c543832d4e0426269')
sha256sums_aarch64=('9c86a5a85186515b2f88721d206ea5391c8ecbb1cfba823414360976734b9f80')
source=('tubehaus.sh' 'fonts.conf')
sha256sums=('b9c6ddde631dcc15e044f5415f1b897d5296449ece4d27f7593faeae46cf5fa1'
            'a624d229c74e7ced65a8168de25cf5aa2180ce1d9c7b7ed88c739caeb50a252e')
noextract=("TubeHaus-${pkgver}-linux-amd64.deb" "TubeHaus-${pkgver}-linux-arm64.deb")

package() {
  local deb
  for deb in "${srcdir}"/TubeHaus-${pkgver}-linux-*.deb; do
    bsdtar -xOf "${deb}" 'data.tar.*' | bsdtar -xf - -C "${pkgdir}"
  done
  install -Dm644 "${pkgdir}/opt/tubehaus/lib/tubehaus-TubeHaus.desktop" "${pkgdir}/usr/share/applications/tubehaus.desktop"
  sed -i 's|^Exec=/opt/tubehaus/bin/TubeHaus|Exec=/usr/bin/tubehaus|' "${pkgdir}/usr/share/applications/tubehaus.desktop"
  install -Dm644 "${pkgdir}/opt/tubehaus/lib/TubeHaus.png" "${pkgdir}/usr/share/pixmaps/tubehaus.png"
  install -Dm755 "${srcdir}/tubehaus.sh" "${pkgdir}/usr/bin/tubehaus"
  install -Dm644 "${srcdir}/fonts.conf" "${pkgdir}/usr/share/tubehaus/fonts.conf"
}
