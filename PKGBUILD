# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=invocra-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="A terminal dashboard for GitLab CI across projects and servers, with per-project branch selection"
arch=('x86_64')
url="https://github.com/dsszs3333/invocra"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dsszs3333/invocra/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/invocra-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('066e03e8962b6c5b088bea744134186355f57bbf2b7d0f0e97dcafc2fd5ae755')
sha256sums_x86_64=('9dd6d3de37d075d34d9db580594e79361399087b59d7fea8c1a6c15e6c5489dc')

package() {
  install -Dm755 "invocra" "${pkgdir}/usr/bin/invocra"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
