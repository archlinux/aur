# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ansible-static-lint-bin
_pkgname=ansible-static-lint
pkgver=0.8.0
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
sha256sums_x86_64=('d71b4f2a578acc46bb4d8fc2b15fa632e3ce79f77729f46e1867da19c143e895')
sha256sums_aarch64=('7676f45261af957db04f2dde9d5c6ffee77aab9df742e2254a63284e127d500f')

package() {
  install -Dm755 astl -t "${pkgdir}/usr/bin"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
