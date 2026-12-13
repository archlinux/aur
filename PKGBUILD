# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgname=pacmate-bin
pkgver=1.3.1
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

sha256sums_x86_64=('38b2a48d2dd508a9c0890bfed7ff31fbee94422174818156e208390320db9407')
sha256sums_i686=('a6ea2a1e243ecb4144d811b27cc6ed4f82c7fb2a830def1c4691c42a3a70d1f7')
sha256sums_aarch64=('56c62cb7aa0a8691fdaee37f35f46509ae70700394930cb2e580fc6cb3ce59bc')
sha256sums_armv7h=('e773138f4ecb33d5ad370f6fed88e2c4a18a02fea8fd730bccd318d4785820de')

package() {
    install -Dm755 "pacmate" "${pkgdir}/usr/bin/pacmate"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
}
