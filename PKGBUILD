# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=well-laid-plans-cli-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Agent-native Go CLI (wlp) and companion Agent Skill for Well-Laid Plans"
arch=('x86_64' 'aarch64')
url="https://github.com/Sheyiyuan/well-laid-plans"
license=('MIT')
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
  '9fd64ba257a8303c16391e52333c207fa2cda3a8223a3fefbc061b60972f0100'
)
sha256sums_x86_64=(
  '1a92990da0c48af1b3fc7dbaff5c4c14c37b20358d6d86ee18e465b9b8b3d4f0'
)
sha256sums_aarch64=(
  '87ebc269f1bf28500f95984aaaa5ba906b3e71de1ce667a23dad6ec0f9499551'
)

package() {
  install -Dm755 "${srcdir}/wlp" "${pkgdir}/usr/bin/wlp"
  install -Dm644 "${srcdir}/skills/well-laid-plans/SKILL.md" \
    "${pkgdir}/usr/share/well-laid-plans/skills/well-laid-plans/SKILL.md"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
