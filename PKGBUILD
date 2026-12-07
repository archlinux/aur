# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=keycard-cli-bin
pkgver=4.0.2
pkgrel=1
pkgdesc="Command-line tool and shell to manage Keycard smart cards"
arch=('x86_64' 'aarch64')
url="https://github.com/keycard-tech/keycard-cli"
license=('MPL-2.0')
depends=('glibc' 'pcsclite')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/keycard-tech/keycard-cli/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/keycard-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/keycard-linux-arm64")
sha256sums=('86299535d4d06830eb8e53a37d074d7b51345eedfbe7edd89a1656bf35077662')
sha256sums_x86_64=('c1c95a72424d577bc53909481fa390fcf3ec9f910877e94c472f2a9f8e4cba5e')
sha256sums_aarch64=('71e124c3a6f60a32aece1f399c290ea7f31cdccf24774df5802ee91607215d9e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/keycard"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
