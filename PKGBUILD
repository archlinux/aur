# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=well-laid-plans-cli-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Agent-native Go CLI (wlp) and companion Agent Skill for Well-Laid Plans"
arch=('x86_64' 'aarch64')
url="https://github.com/Sheyiyuan/well-laid-plans"
license=('MIT')
depends=('libwebp-utils')
provides=('well-laid-plans-cli' 'wlp')
conflicts=('well-laid-plans-cli' 'wlp')
options=('!strip' '!debug')
install="${pkgname}.install"
source=(
  "well-laid-plans-skill_${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/well-laid-plans-skill_${pkgver}.tar.gz"
)
source_x86_64=(
  "wlp_${pkgver}_linux_amd64.tar.gz::${url}/releases/download/v${pkgver}/wlp_${pkgver}_linux_amd64.tar.gz"
)
source_aarch64=(
  "wlp_${pkgver}_linux_arm64.tar.gz::${url}/releases/download/v${pkgver}/wlp_${pkgver}_linux_arm64.tar.gz"
)
sha256sums=(
  '98f6849faffb53c29ee4d3cae3c57204691cf266c5db4b06b5b51f85c09d9d0a'
)
sha256sums_x86_64=(
  '7c17ae64e32f56a300262281008ead25aa347ec3d7e48bd1724da3033a9346ee'
)
sha256sums_aarch64=(
  '3dd29b39face8d439c4b8280cabf3725221ed2c06ccbc4cdcbed8222c0b329ee'
)

package() {
  install -Dm755 "${srcdir}/wlp" "${pkgdir}/usr/bin/wlp"
  install -Dm644 "${srcdir}/skills/well-laid-plans/SKILL.md" \
    "${pkgdir}/usr/share/well-laid-plans/skills/well-laid-plans/SKILL.md"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
