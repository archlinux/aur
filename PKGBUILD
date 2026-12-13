# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ubi-bin
_pkgname=ubi
pkgver=0.14.0
pkgrel=1
pkgdesc="Universal binary installer for release binaries from GitHub, GitLab and Forgejo"
arch=('x86_64' 'aarch64')
url="https://github.com/houseabsolute/ubi"
license=('MIT OR Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/houseabsolute/ubi/v${pkgver}/LICENSE-MIT"
        "${_pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/houseabsolute/ubi/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ubi-Linux-musl-x86_64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ubi-Linux-musl-arm64.tar.gz")
sha256sums=('79fc5663d9e9e86766df983e4ccd3635d2a1d847af04673a89b976e20117af5a'
            'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('f64ed7631b97324e7d415e71383bb8f14d09a6dd0ab7c0c54c7324423e735572')
sha256sums_aarch64=('39c43195f0ebb63fc72eae2afc61cedd86e865e56bc0904347f5a6af54099989')

package() {
  install -Dm755 ubi -t "${pkgdir}/usr/bin"
  install -Dm644 README.md Changes.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
