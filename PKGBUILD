# Maintainer: levinion <https://github.com/levinion>
pkgname=stor-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="A simpler GNU Stow alternative in Rust (prebuilt binary)"
arch=('x86_64')
url='https://github.com/levinion/stor'
license=('GPL-3.0-only')
provides=('stor')
conflicts=('stor')
source_x86_64=("https://github.com/levinion/stor/releases/download/v${pkgver}/stor-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('6298fade8b16d3b6ded95dae2b0cf4e000e5e7eec75ca62551a338142155644d')

package() {
  install -Dm755 "${srcdir}/stor" "${pkgdir}/usr/bin/stor"
  install -Dm644 "${srcdir}/completions/zsh/_stor" \
    "${pkgdir}/usr/share/zsh/site-functions/_stor"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
