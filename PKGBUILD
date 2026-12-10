# Maintainer: Kevin Boss <4927587+kevinboss@users.noreply.github.com>
pkgname=claudefm-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Play the Claude FM live stream in the terminal, drawn as coloured characters (unofficial)"
arch=('x86_64')
url="https://github.com/kevinboss/claudefm"
license=('GPL-3.0-or-later' 'LGPL-3.0-or-later' 'MIT')
depends=('libpulse')
optdepends=('intel-media-driver: hardware video decoding on Intel graphics'
            'mesa: hardware video decoding on AMD graphics'
            'nvidia-utils: hardware video decoding on NVIDIA graphics')
provides=('claudefm')
conflicts=('claudefm')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/claudefm-v${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('8ea265af8e71935f4d52afc5befe347e0ebc5f82dc6e217b89c4de5eba767ca5')

package() {
  cd "${srcdir}/claudefm-v${pkgver}-linux-x64"
  install -Dm755 claudefm "${pkgdir}/usr/bin/claudefm"
  install -Dm644 claudefm.desktop "${pkgdir}/usr/share/applications/claudefm.desktop"
  install -Dm644 claudefm.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/claudefm.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 LICENSE.ffmpeg.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.ffmpeg.txt"
  install -Dm644 THIRD-PARTY.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY.md"
}
