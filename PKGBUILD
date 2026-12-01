# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgname=pacmate-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="Interactive terminal UI wrapper for pacman"
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
url="https://gitlab.com/nathanchere/pacmate"
license=('Apache-2.0')
depends=('pacman')
optdepends=('sudo: default privilege escalation helper')
provides=('pacmate')
conflicts=('pacmate')

_base_url="https://gitlab.com/api/v4/projects/76014792/packages/generic/pacmate/v${pkgver}"

source_x86_64=("${_base_url}/pacmate_v${pkgver//./_}_amd64.tar.gz")
source_i686=("${_base_url}/pacmate_v${pkgver//./_}_386.tar.gz")
source_aarch64=("${_base_url}/pacmate_v${pkgver//./_}_arm64.tar.gz")
source_armv7h=("${_base_url}/pacmate_v${pkgver//./_}_arm.tar.gz")

sha256sums_x86_64=('34d82b0a42a31a0c62efa8b9e8bf3c0de1ed825c4d38db51822b5455c51dd4ed')
sha256sums_i686=('5e89376b7ec94d8345c18128a34ce7c6d780d5a33cbe03d1bec2bfa011371702')
sha256sums_aarch64=('0be573182218f8e93a0cf38e5456644da42cb5bce487a6385fbf5216df9bfd93')
sha256sums_armv7h=('90a88795277b2b5c6cc1b73a8a1424d770fc109ab1794f7eaa01fee13892fe87')

package() {
    install -Dm755 "pacmate" "${pkgdir}/usr/bin/pacmate"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
}
