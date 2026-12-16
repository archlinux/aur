# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dingtalk-workspace-cli-bin
pkgver=1.0.73
pkgrel=1
pkgdesc="DingTalk Workspace is an officially open-sourced cross-platform CLI tool from DingTalk"
arch=('x86_64' 'aarch64')
url="https://github.com/DingTalk-Real-AI/dingtalk-workspace-cli"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dws-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dws-linux-arm64.tar.gz")
sha256sums_x86_64=('6234addaf2f46f077b3e7b1f25ec488cc0de6efa440164c72d4133b9353ec325')
sha256sums_aarch64=('246735f0301f440e7f0539ec37f5a36da8d552a96a51bf340abf779b035b4874')

package() {
  install -Dm755 "./dws" "${pkgdir}/usr/bin/dws"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
