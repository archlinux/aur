# Maintainer: István Molnár <molnaristvan81@proton.me>

pkgname=icloud-rs-bin
_pkgname=icloud-rs
pkgver=0.1.3
pkgrel=1
pkgdesc="Native Rust Apple iCloud CLI: Drive sync, Photos, Find My, Mail, Notes, 2FA"
arch=('x86_64')
url="https://github.com/molnari811023/icloud-rs"
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
)
optdepends=(
  'org.freedesktop.secrets: native OS keyring for --save-password'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
options=('!strip')
source=("${_pkgname}-v${pkgver}-x86_64-linux.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-x86_64-linux.tar.gz")
sha256sums=('37bbb2bb8c91db2f6d386e7bc21291aeb500dbec028fbb59e68b035bacb0b539')

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  install -Dm755 icloud-rs "${pkgdir}/usr/bin/icloud-rs"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
