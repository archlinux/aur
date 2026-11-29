pkgname=vleer-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='Music, but without the subscription'
arch=('x86_64' 'aarch64')
url='https://vleer.app'
license=('AGPL-3.0-only')
depends=('alsa-lib' 'fontconfig' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader')
makedepends=('minisign')
optdepends=('wayland: Wayland support')
provides=('vleer')
conflicts=('vleer' 'vleer-nightly-bin' 'vleer-git')
options=('!strip' '!debug')

source_x86_64=("https://cdn.vleer.app/release/Vleer-${pkgver}-x86_64.tar.gz"
               "https://cdn.vleer.app/release/Vleer-${pkgver}-x86_64.tar.gz.minisig")
source_aarch64=("https://cdn.vleer.app/release/Vleer-${pkgver}-aarch64.tar.gz"
                "https://cdn.vleer.app/release/Vleer-${pkgver}-aarch64.tar.gz.minisig")
sha256sums_x86_64=('ec6364d1207b3756cf6fcf64fa9ed2d811f5a92ac5783883a1a1516bbea7e3b0'
                   'SKIP')
sha256sums_aarch64=('802dd1ca3d56ac27a84b14dcbae9df38befc818c4a16dc80778569198018e581'
                    'SKIP')

prepare() {
  minisign -Vm "Vleer-${pkgver}-${CARCH}.tar.gz" -P 'RWRh5nLZjKooTcjP0/fbHq6xIgU9c+QhLjaVPg6gqWv1MuNRV1RWgu28'
}

package() {
  cd "vleer-${pkgver}-${CARCH}"

  install -Dm755 bin/vleer "${pkgdir}/usr/bin/vleer"
  install -Dm644 share/applications/vleer.desktop "${pkgdir}/usr/share/applications/vleer.desktop"
  for size in 128 256 512; do
    install -Dm644 "share/icons/hicolor/${size}x${size}/apps/vleer.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/vleer.png"
  done
  install -Dm644 share/vleer/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
