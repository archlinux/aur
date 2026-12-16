# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iam-policy-autopilot-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Static code analysis tool that generates baseline AWS IAM policies"
arch=('x86_64' 'aarch64')
url="https://github.com/awslabs/iam-policy-autopilot"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/awslabs/iam-policy-autopilot/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/iam-policy-autopilot-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/iam-policy-autopilot-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('09e8a9bcec8067104652c168685ab0931e7868f9c8284b66f5ae6edae5f1130b')
sha256sums_x86_64=('44ff8f791bec85e24fa3c482515b19897a7e94c68f4c43d71cf84fcec9f82fbc')
sha256sums_aarch64=('06772485bb11817ef7f960f62e9801456dc8328b6f2dfcb4e57a77f3d3f08d3a')

package() {
  install -Dm755 "iam-policy-autopilot" "${pkgdir}/usr/bin/iam-policy-autopilot"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
