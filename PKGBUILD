# Maintainer: sohanemon <sohanemon@outlook.com>

pkgname=kanman-bin
pkgver=1.2.2
pkgrel=1
pkgdesc="App-aware Kanata: switches layers for the focused app"
arch=('x86_64' 'aarch64')
url="https://github.com/sohanemon/kanman"
license=('MIT')
depends=('kanata')
provides=('kanman')
conflicts=('kanman')
source=("LICENSE::https://raw.githubusercontent.com/sohanemon/kanman/1fea0fe7e9a7ab2c935c9698189c3c6221a91183/LICENSE")
source_x86_64=("kanman-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/kanman-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("kanman-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/kanman-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('5e5bc422977d705bbdc3718697470298803b32b9b53fd5d2dd5309b37dd2d5ad')
sha256sums_x86_64=('6b004d6c82b4a885c293a1e978c81635d1b25b989ee38a8d0fadbe346807da37')
sha256sums_aarch64=('2b870f94051cda702c5e527a0654b52ff1cd728fa762bedb61082c00b863c616')

package() {
  install -Dm755 "${srcdir}/kanman" "${pkgdir}/usr/bin/kanman"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
