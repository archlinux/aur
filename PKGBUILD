# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-arch-lint-bin
pkgver=1.19.3
pkgrel=1
pkgdesc="Architecture linter for Go projects"
arch=('x86_64' 'aarch64')
url="https://github.com/fe3dback/go-arch-lint"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/go-arch-lint_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/go-arch-lint_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('fe51282173046a0f2d6f97a5d54505bef7e85fbb2090d411e74cbc8a31182db5')
sha256sums_aarch64=('8addd2e70e254520e164ddf63cd690bdd40bb57f797199ceac684ffe1ca4e72a')

package() {
  install -Dm755 "go-arch-lint" "${pkgdir}/usr/bin/go-arch-lint"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
