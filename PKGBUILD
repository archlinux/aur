# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=ipatool-bin
_pkgname=IPATool
pkgver=2.8.2
pkgrel=1
pkgdesc="Command-line tool that allows you to search for iOS, iPadOS, tvOS, visionOS, and macOS apps on the App Store, and download .ipa or macOS .pkg app packages."
arch=(
    'aarch64'
    'x86_64'
)
url="https://github.com/majd/ipatool"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=('glibc')
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/majd/ipatool/v${pkgver}/LICENSE")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz")
sha256sums=('3466fcf0483597283e184031a9f1f0d142d7f41004452cf7714182742a503a95')
sha256sums_aarch64=('7879ecc53bb11b2a990c5bcd5c17ac8f1c987f3f1186ab25c4a284c5e06bea30')
sha256sums_x86_64=('96f014c9f7a46e0ea3770b87808c2cccb60b18ba4cf85e806dfcb91bea485d0c')
package() {
    install -Dm755 "${srcdir}/bin/${pkgname%-bin}-${pkgver}-linux-"* "${pkgdir}/usr/bin/${pkgname%-bin}"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}