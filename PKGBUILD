# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miniblue-bin
_pkgname=miniblue
pkgver=0.8.0
pkgrel=1
pkgdesc="Local emulator of Azure services for testing and development, with the azlocal CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/moabukar/miniblue"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/moabukar/miniblue/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/miniblue-linux-amd64"
               "azlocal-${pkgver}-x86_64::${_dl}/azlocal-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/miniblue-linux-arm64"
                "azlocal-${pkgver}-aarch64::${_dl}/azlocal-linux-arm64")
sha256sums=('9b223bd1c5e11905b05ba45fa2cd5ff78bab289a4098e3d76b6abf154ed4deb0')
sha256sums_x86_64=('c353db0074c41e25e9206138387dbc18e204a36b5372ce023ee79361bce2b230'
                   '804e0558a2bdad0d973913eec94e8ea323a176cae5eda5ceca4df71bd46a25aa')
sha256sums_aarch64=('16a3b38c6bfd6d9daee53e4abe9568994c95564e261e11d01e96b863da06ec07'
                    '4f61b397d9cd3c38e3bb102eba777fd038224e61194e7901d331c36d32f8dc35')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/miniblue"
  install -Dm755 "azlocal-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/azlocal"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
