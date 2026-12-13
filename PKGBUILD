# Maintainer: syst3mctl <support@usectl.com>
pkgname=usectl
pkgver=2.19.1
pkgrel=1
pkgdesc="CLI for the usectl deployment platform"
arch=('x86_64' 'aarch64')
url="https://github.com/syst3mctl/usectl-cli"
license=('MIT')
depends=('glibc')
source_x86_64=("${url}/releases/download/v${pkgver}/usectl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/usectl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('5ca4ced7f5ae83c2d3afdc373d185ab561cb2cbe3d54dc187e8c2aea12185086')
sha256sums_aarch64=('86afadc889b710e6d74eb70b4069083e156321e6296451518cbf7712ba84dffe')
package() {
  install -Dm755 usectl "$pkgdir/usr/bin/usectl"
}
