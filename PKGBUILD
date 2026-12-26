# Maintainer: sakkkurai <zenpawlabs@protonmail.com>
pkgname=skypaw-bin
pkgver=2.1.0
pkgrel=1
pkgdesc="Minimal weather CLI for the terminal 🌤"
arch=('x86_64' 'aarch64')
url="https://github.com/zenpaw-labs/skypaw"
license=('MIT')
provides=('skypaw')
conflicts=('skypaw')

source_x86_64=("skypaw-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/skypaw_linux_amd64")
source_aarch64=("skypaw-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/skypaw_linux_arm64")

sha256sums_x86_64=('350f89e3cfa6ddaa9511852f062b4c372f42970b7b7da7b90f9aafe803205980')
sha256sums_aarch64=('990c1a1de7b17f22c1635c21fd0ad53cbee17b0a2610dfefd31c2e806cd5b843')

package() {
    install -Dm755 "${srcdir}/skypaw-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/skypaw"
}
