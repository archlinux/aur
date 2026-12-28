# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=filter-repo-rs-bin
_pkgname=filter-repo-rs
pkgver=1.3.1
pkgrel=1
pkgdesc="Fast Rust implementation of git-filter-repo for rewriting Git history"
arch=('x86_64')
url="https://github.com/cactusinhand/filter-repo-rs"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/cactusinhand/filter-repo-rs/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/filter-repo-rs-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('edc523a40ba6771bc17ece1a418256204ed1a7724bbece48da5cede615535ea3')
sha256sums_x86_64=('b1e36645b5a7502d2ba9210ca47f67be6c18fb7b6851a0de6dcb907277f16d22')

package() {
  install -Dm755 filter-repo-rs "${pkgdir}/usr/bin/filter-repo-rs"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
