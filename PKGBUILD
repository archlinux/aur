# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lazyagent-go-bin
pkgver=0.16.3
pkgrel=1
pkgdesc="Monitor all your coding agents from one terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/illegalstudio/lazyagent"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'lazyagent-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/lazyagent-cli_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/lazyagent-cli_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('985c9ba77b4aeb9004e280b84608b718acbfe2167aed9db3f71f6062f87ba979')
sha256sums_aarch64=('022f40c8d2ec2cd87ade8db0813aeb4778cc43da8297d85d1d8d0d3531fe6b4f')

package() {
  install -Dm755 "lazyagent" "${pkgdir}/usr/bin/lazyagent"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
