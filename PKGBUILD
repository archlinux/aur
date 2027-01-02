# Maintainer: Aarav Maloo <aaravmaloo06@gmail.com>
pkgname=blob-bin
pkgver=1.6.0
pkgrel=1
pkgdesc="A minimal note manager that stays out of your way."
arch=('x86_64' 'aarch64')
url="https://github.com/aaravmaloo/blob"
license=('GPL-2.0-only')
provides=('blob')
conflicts=('blob')

source_x86_64=("https://github.com/aaravmaloo/blob/releases/download/v${pkgver}/blob-linux-amd64")
source_aarch64=("https://github.com/aaravmaloo/blob/releases/download/v${pkgver}/blob-linux-arm64")

sha256sums_x86_64=('d2783481bcbdfcaac33b8f886eda7d34f72925410cfc089a2b8a03c8dd456b8f')
sha256sums_aarch64=('c36d89ecafabae40b8d540485283f9e81292a9df9b27bdf4eac4f71117e418fa')

package() {
    if [ "$CARCH" = "x86_64" ]; then
        install -Dm755 "${srcdir}/blob-linux-amd64" "${pkgdir}/usr/bin/blob"
    else
        install -Dm755 "${srcdir}/blob-linux-arm64" "${pkgdir}/usr/bin/blob"
    fi
}
