# Maintainer: insmtr <insmtr@insmtr.cn>

pkgname=rime-ice-erjian
pkgver=1.1.0
pkgrel=1
pkgdesc='雾凇拼音二简字开关：用 OpenCC 把候选转换成《第二次汉字简化方案（草案）》第一、二表字形'
arch=('any')
url='https://github.com/invinciblesmalltree/rime-ice-erjian'
license=('GPL-3.0-only' 'MIT')
depends=('librime')
optdepends=(
  'rime-ice-git: 雾凇拼音（也可以自己装在 Rime 用户文件夹）'
  'ttf-plangothic: 显示扩展区的二简字（黑体）'
  'ttf-jigmo: 显示扩展区的二简字（宋体）'
)
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1b6b4096a5d8229d21ef459c2769028289d9a20e7a20e2a0f3fa8801c318dcdb')

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm644 opencc/erjian{1,2}.{json,txt} -t "${pkgdir}/usr/share/rime-data/opencc/"
  install -Dm644 rime_ice_erjian.yaml -t "${pkgdir}/usr/share/rime-data/"

  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 data/LICENSE-erjian-convert -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
