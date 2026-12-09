# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=slashdocs-bin
pkgver=0.6.1
pkgrel=1
pkgdesc="Let AI agents publish reviewable HTML documents"
arch=('x86_64' 'aarch64')
url="https://github.com/razorpay/slashdocs"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/slashdocs_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/slashdocs_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('086db208ec9feae3f03f8cc6342e1503d31647c7fdb7a8a4d875c2307a0d88ac')
sha256sums_aarch64=('91729516b5ee79c390353add1f115c7ffcb6441b4ecf94097c04f33f305b967d')

package() {
  install -Dm755 "slashdocs" "${pkgdir}/usr/bin/slashdocs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
