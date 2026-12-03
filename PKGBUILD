# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dingtalk-workspace-cli-bin
pkgver=1.0.71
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
sha256sums_x86_64=('5fbd26ca9861cefef071b02c0bde05826abb9bc48226bc4644d8f6d3d34dce2f')
sha256sums_aarch64=('615b8d5eea72961b008b4b5cbc7c734c6ef88e5d4615e0320deba067cd48d851')

package() {
  install -Dm755 "./dws" "${pkgdir}/usr/bin/dws"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
