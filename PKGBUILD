# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubesplaining-bin
pkgver=1.6.0
pkgrel=1
pkgdesc="Kubernetes security assessment for RBAC, pod escape and privilege escalation paths"
arch=('x86_64' 'aarch64')
url="https://github.com/0hardik1/kubesplaining"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kubesplaining_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kubesplaining_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('8edb62b0efdcc5dcfe5a5acee296cb0b6c09d9c5d878e726ae36c4371c071238')
sha256sums_aarch64=('ac24bcb61810020c1eca41c0be50011516e55c8ea3cece8061b8ced992ea1ea6')

package() {
  install -Dm755 "kubesplaining" "${pkgdir}/usr/bin/kubesplaining"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
