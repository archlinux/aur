# Maintainer: sandwichfarm <sandwich.farm@protonmail.com>

pkgname=nsyte-bin
pkgver=0.29.1
pkgrel=1
pkgdesc="Publish your site to nostr and blossom servers"
arch=('x86_64')
url="https://github.com/sandwichfarm/nsyte"
license=('MIT')
provides=('nsyte')
conflicts=('nsyte' 'nsite-git')
source_x86_64=(
  "nsyte-linux-${pkgver}::${url}/releases/download/v${pkgver}/nsyte-linux-${pkgver}"
)
sha256sums_x86_64=('678b06e7ac23afa4c327218570b05ef68e52ee91fb4a95e261bf1e124bdfb05e')

package() {
  install -Dm755 "nsyte-linux-${pkgver}" "${pkgdir}/usr/bin/nsyte"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" <<LICENSE
MIT License - see https://github.com/sandwichfarm/nsyte/blob/main/LICENSE
LICENSE
}
