# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gpt-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="G-Portugol: a high-level programming language in Portuguese, compiler and interpreter"
arch=('x86_64')
url="https://github.com/gportugol/gpt"
license=('GPL-2.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'pcre2')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/gportugol/gpt/${pkgver}/COPYING")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gpt-linux-x86_64.tar.gz")
sha256sums=('984fbdeb215a0fdf59bbc0b0d7626f4000125c7b3134aeb527267693bac5c17c')
sha256sums_x86_64=('b98e56bb4db67a01740148f74037dee728b78f67ca5eb281bf40153c84c545c4')

package() {
  install -Dm755 "gpt-${pkgver}/bin/gpt" "${pkgdir}/usr/bin/gpt"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "gpt-${pkgver}/share/doc/gpt/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "gpt-${pkgver}/share/man/man1/gpt.1" -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 "gpt-${pkgver}/share/man/pt_BR/man1/gpt.1" -t "${pkgdir}/usr/share/man/man1"
}
