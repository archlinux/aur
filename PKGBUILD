# Maintainer: brianmatzelle <bmatzelle12@gmail.com>
pkgname=bookokrat-bin
pkgver=0.3.14
pkgrel=1
pkgdesc="Terminal-based EPUB and PDF reader with rich TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/bugzmanov/bookokrat"
license=('AGPL-3.0-only')
depends=('fontconfig' 'gcc-libs' 'glibc')
provides=('bookokrat')
conflicts=('bookokrat')

source_x86_64=(
  "https://github.com/bugzmanov/bookokrat/releases/download/v${pkgver}/bookokrat-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
)
source_aarch64=(
  "https://github.com/bugzmanov/bookokrat/releases/download/v${pkgver}/bookokrat-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz"
)
sha256sums_x86_64=('9f166acf8eab272ed517cca5225bbcae436b347f17e139a7b3b29bda78466e60')
sha256sums_aarch64=('ef58db0044988d2576950ff97944e626f844d50b45c5b4ce668a0bce3b9dce3c')

package() {
  install -Dm755 bookokrat "${pkgdir}/usr/bin/bookokrat"
}
