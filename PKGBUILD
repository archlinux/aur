# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ansible-static-lint-bin
_pkgname=ansible-static-lint
pkgver=0.7.2
pkgrel=1
pkgdesc="Static Ansible linter in Go that needs no Ansible installation"
arch=('x86_64' 'aarch64')
url="https://github.com/arhuman/ansible-static-lint"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ansible-static-lint_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ansible-static-lint_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('70f58f209ec9b1000f09676d874aa5c3a16096630b486ed143a25531c9484159')
sha256sums_aarch64=('a844d64af49212d29fd11ac4c268e316fee5f103f7e19e27811ebfa3f36d366d')

package() {
  install -Dm755 astl -t "${pkgdir}/usr/bin"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
