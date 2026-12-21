# Maintainer: insmtr <insmtr@insmtr.cn>

pkgname=rime-ice-erjian
pkgver=1.0.0
pkgrel=1
pkgdesc='雾凇拼音二简字开关：用 OpenCC 把候选转换成《第二次汉字简化方案（草案）》第一、二表字形'
arch=('any')
url='https://github.com/invinciblesmalltree/rime-ice-erjian'
license=('GPL-3.0-only' 'MIT')
depends=('librime')
optdepends=(
  'rime-ice-git: 雾凇拼音（也可以自己装在 Rime 用户文件夹）'
  'ttf-babelstone-han: 显示扩展 G 区及以后的二简字'
)
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('95c9bc4e42a7dbca3f0901ed6d2f2df2a158029f7e2f8cd23d9fb6eeaecde471')

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm644 opencc/erjian{1,2}.{json,txt} -t "${pkgdir}/usr/share/rime-data/opencc/"
  install -Dm644 rime_ice_erjian.yaml -t "${pkgdir}/usr/share/rime-data/"

  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 data/LICENSE-erjian-convert -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
