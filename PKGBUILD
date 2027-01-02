# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubesplaining-bin
pkgver=1.7.0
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
sha256sums_x86_64=('7a82f59df88cb3e7f9d1cdd549a4841b8eccb5946c8767d9385b6f8244f602a6')
sha256sums_aarch64=('cb5f7d4686863482c1ae813be24a1e4480bda86316263abdfacd2d4340844c7d')

package() {
  install -Dm755 "kubesplaining" "${pkgdir}/usr/bin/kubesplaining"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
