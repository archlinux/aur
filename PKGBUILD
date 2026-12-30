# Maintainer: Samiul Quoreshi Sourav <sourav at l3v11.eu.org>

pkgname=rusthound-ce-bin
_pkgname=${pkgname%-bin}
pkgver=2.5.54
pkgrel=1
pkgdesc="BloodHound CE collector written in Rust with LDAP(S) or ADWS support (binary release)"
arch=('x86_64' 'aarch64')
url="https://github.com/g0h4n/rusthound-ce"
license=('MIT')
depends=('glibc' 'libgcc' 'krb5')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
options=('!strip')
source=("LICENSE::https://github.com/g0h4n/rusthound-ce/raw/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-v${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-Linux-gnu-x86_64.tar.gz")
source_aarch64=("${_pkgname}-v${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-Linux-gnu-arm64.tar.gz")
sha256sums=('9ae972dca0cef6475d3b4509934e5259a5e1d73f78614b2c3b8a346838a717e1')
sha256sums_x86_64=('3f6373a5a69ce43dba11182d7f5e69af9d220d947f5f63ae80499bc5b4595326')
sha256sums_aarch64=('d34c3f158228fe54d663a8aadd0b16b9f39cf1d94f90ac179ffe4b1dc53a852c')

package() {
  install -Dm755 "$srcdir/${_pkgname}" "$pkgdir/usr/bin/${_pkgname}"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
