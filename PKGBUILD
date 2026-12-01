# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cc-code-bin
pkgver=0.6.303
pkgrel=1
pkgdesc="Fast, lightweight Claude Code alternative built in Rust with Ratatui TUI, ACP protocol support"
arch=('x86_64' 'aarch64')
url="https://github.com/cc-claws/cc-code"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_tag="npm-v${pkgver}"
_dl="${url}/releases/download/${_tag}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/cc-claws/cc-code/${_tag}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cc-code-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cc-code-linux-aarch64.tar.gz")
sha256sums=('c408d05766b1622a522880f05e98f54feb738686113a9427ac7bdbf39c0b5144')
sha256sums_x86_64=('3a6fa090443bcbdea48f2450d6b3753610064dea2a2063f0657c9a312b176c77')
sha256sums_aarch64=('389303fb2a5e3f12549a63914cd02062e5560f403b6fee872d1d4ed8e7484667')

package() {
  install -Dm755 "cc-code-linux-${CARCH}" "${pkgdir}/usr/bin/cc-code"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
