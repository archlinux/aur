# Maintainer: syst3mctl <support@usectl.com>
pkgname=usectl
pkgver=2.19.0
pkgrel=1
pkgdesc="CLI for the usectl deployment platform"
arch=('x86_64' 'aarch64')
url="https://github.com/syst3mctl/usectl-cli"
license=('MIT')
depends=('glibc')
source_x86_64=("${url}/releases/download/v${pkgver}/usectl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/usectl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('651ac36ef50eb9fb355d48fee07999f0a99d38c7c5015b6c4bdd10a2c65d9b50')
sha256sums_aarch64=('b3ffd8a28fc15e24440e96ae887107b93564d7a3fbb7883aec7a01f4f6fdc927')
package() {
  install -Dm755 usectl "$pkgdir/usr/bin/usectl"
}
