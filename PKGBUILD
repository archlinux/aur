# Maintainer: Vinycius <vinycius.florencio@gmail.com>

pkgname=pagbank-cli-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="CLI completa em Rust para as APIs do PagBank"
arch=('x86_64' 'aarch64')
url="https://github.com/vinycalves/pagbank-cli"
license=('MIT')
provides=('pb')
conflicts=('pb')
source_x86_64=("${url}/releases/download/v${pkgver}/pb-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/pb-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('0019dfc4b32d63c1392aa264aed2253c1e0c2fb09216f8e2cc269bbfb8bb49b5')
sha256sums_aarch64=('0019dfc4b32d63c1392aa264aed2253c1e0c2fb09216f8e2cc269bbfb8bb49b5')

package() {
    install -Dm755 pb "${pkgdir}/usr/bin/pb"
}
