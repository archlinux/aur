pkgname=vleer-nightly-bin
pkgver=0.2.1_nightly.20261128.455
pkgrel=1
pkgdesc='Music, but without the subscription (nightly build)'
arch=('x86_64' 'aarch64')
url='https://vleer.app'
license=('AGPL-3.0-only')
depends=('alsa-lib' 'fontconfig' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader')
makedepends=('minisign')
optdepends=('wayland: Wayland support')
provides=('vleer')
conflicts=('vleer' 'vleer-bin' 'vleer-git')
options=('!strip' '!debug')

_ver=${pkgver//_/-}

source_x86_64=("https://cdn.vleer.app/nightly/Vleer-${_ver}-x86_64.tar.gz"
               "https://cdn.vleer.app/nightly/Vleer-${_ver}-x86_64.tar.gz.minisig")
source_aarch64=("https://cdn.vleer.app/nightly/Vleer-${_ver}-aarch64.tar.gz"
                "https://cdn.vleer.app/nightly/Vleer-${_ver}-aarch64.tar.gz.minisig")
sha256sums_x86_64=('0b5d3a4726d47a7c4be3ed015bffe20f2794ff38de934c5031c6b4d76427227c'
                   'SKIP')
sha256sums_aarch64=('89ba853323580fd76fcf7e77057bb0066650349f766532403d62d4d8cd1814ac'
                    'SKIP')

prepare() {
  minisign -Vm "Vleer-${_ver}-${CARCH}.tar.gz" -P 'RWRh5nLZjKooTcjP0/fbHq6xIgU9c+QhLjaVPg6gqWv1MuNRV1RWgu28'
}

package() {
  cd "vleer-${_ver}-${CARCH}"

  install -Dm755 bin/vleer "${pkgdir}/usr/bin/vleer"
  install -Dm644 share/applications/vleer.desktop "${pkgdir}/usr/share/applications/vleer.desktop"
  for size in 128 256 512; do
    install -Dm644 "share/icons/hicolor/${size}x${size}/apps/vleer.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/vleer.png"
  done
  install -Dm644 share/vleer/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
