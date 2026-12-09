# Maintainer: Pierre Le Gall

pkgname=dexter-bin
pkgver=0.8.1
pkgrel=1
pkgdesc="A fast, full-featured Elixir LSP optimized for large Elixir codebases"
arch=('x86_64' 'aarch64')
url="https://github.com/remoteoss/dexter"
license=('MIT')
depends=('sqlite')
provides=('dexter')
conflicts=('dexter')

source_x86_64=("dexter_Linux_x86_64-v${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/dexter_Linux_x86_64.tar.gz")
source_aarch64=("dexter_Linux_arm64-v${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/dexter_Linux_arm64.tar.gz")

sha256sums_x86_64=('74d9fee8b088a7681f6d5fadf420ab6f0ac106492cad0421e7b3528c9ee4211e')
sha256sums_aarch64=('2ecfba814c65ec9122cb31dadc45e9711657d0f61837d2fb23cce387865367ef')

package() {
    case "$CARCH" in
        x86_64)  install -Dm755 dexter_Linux_x86_64/dexter "$pkgdir/usr/bin/dexter" ;;
        aarch64) install -Dm755 dexter_Linux_arm64/dexter  "$pkgdir/usr/bin/dexter" ;;
    esac
}
