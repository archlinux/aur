# Maintainer: kashyap <ksukshavasi@gmail.com>
pkgname=pinel-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="(somewhat) fast text editor written in rust (stable binary release)"
arch=('x86_64' 'aarch64')
url="https://github.com/kashsuks/Pinel"
license=('GPL3')
depends=()
provides=('pinel')
conflicts=('pinel' 'pinel-bin' 'pinel-dev' 'pinel-bin-dev')
source_x86_64=("pinel-$pkgver::https://github.com/kashsuks/Pinel/releases/download/v0.12.0/pinel-linux-x86_64")
source_aarch64=("pinel-$pkgver::https://github.com/kashsuks/Pinel/releases/download/v0.12.0/pinel-linux-arm64")
sha256sums_x86_64=('452438b50adf76ba92bf66b53fd400964b890e4b4ffee71b9b381fff37145c7b')
sha256sums_aarch64=('222bf8b70395460fd25d60c9f753fef9c211b37f7a5ab1e74871796221ce2c3a')

package() {
    install -Dm755 "$srcdir/pinel-$pkgver" "$pkgdir/usr/bin/pinel"
}
