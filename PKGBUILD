# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=arcmd-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Native Markdown editor with a rich-text canvas"
arch=('x86_64' 'aarch64')
url="https://github.com/Ciao1019/ArcMD"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/arcmd-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/arcmd-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('c333e93863a02c1e7b8dd12ae7fec02deb50f8d5725bd34053e273bad6047887')
sha256sums_aarch64=('f3dc24f66fbc32ce56f5cbb6a60eae6d5a30cb7179a87c46ed9f2574e834815e')

package() {
  install -Dm755 "arcmd" "${pkgdir}/usr/bin/arcmd"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/bot-avatars/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/cra/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/katex/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/kokonutui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/lobe-streaming/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/mygo-native-ui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/opensourceui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/quiet-md/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/textus/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
