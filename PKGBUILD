# Maintainer: levinion <https://github.com/levinion>
pkgname=stor-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="A simpler GNU Stow alternative in Rust (prebuilt binary)"
arch=('x86_64')
url='https://github.com/levinion/stor'
license=('GPL-3.0-only')
provides=('stor')
conflicts=('stor')
source_x86_64=("https://github.com/levinion/stor/releases/download/v${pkgver}/stor-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('a1a3737694c527422de2e33e3b817143ecb270b32ce8af793546f892ea6faa44')

package() {
  install -Dm755 "${srcdir}/stor" "${pkgdir}/usr/bin/stor"
  install -Dm644 "${srcdir}/completions/zsh/_stor" \
    "${pkgdir}/usr/share/zsh/site-functions/_stor"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
