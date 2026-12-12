# Maintainer: sakkkurai <zenpawlabs@protonmail.com>
pkgname=skypaw-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Minimal weather CLI for the terminal 🌤"
arch=('x86_64' 'aarch64')
url="https://github.com/zenpaw-labs/skypaw"
license=('MIT')
provides=('skypaw')
conflicts=('skypaw')

source_x86_64=("skypaw-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/skypaw_linux_amd64")
source_aarch64=("skypaw-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/skypaw_linux_arm64")

sha256sums_x86_64=('ff4b1bd986e18f74ba0ce5105228416bacb76990b3e89e7525a4ba7c938a6959')
sha256sums_aarch64=('46366df419a16e62951354090d0aa1052c800d9cfe159540a3d8c6daff9c01b9')

package() {
    install -Dm755 "${srcdir}/skypaw-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/skypaw"
}
