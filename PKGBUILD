# Maintainer: Will Handley <wh260@cam.ac.uk>
pkgname=clifton-bin
pkgver=0.4.0
pkgrel=1
pkgdesc='SSH connection manager for Isambard-AI that retrieves signed SSH certificates'
arch=('x86_64' 'aarch64')
url='https://github.com/isambard-sc/clifton'
license=('MIT')
provides=('clifton')
conflicts=('clifton')

source_x86_64=("${url}/releases/download/${pkgver}/clifton-linux-x86_64")
source_aarch64=("${url}/releases/download/${pkgver}/clifton-linux-aarch64")
sha256sums_x86_64=('0001211d9aa430b870cd8ed103c72e05cff00baa13474c823064afd9be0b7e6d')
sha256sums_aarch64=('f1328ba452a369f8464c256acfd8a9efb66ab2b2748a20329713eb1ef8b56929')

package() {
    install -Dm755 clifton-linux-* "${pkgdir}/usr/bin/clifton"
}
