# Maintainer: syst3mctl <support@usectl.com>
pkgname=usectl
pkgver=2.18.0
pkgrel=1
pkgdesc="CLI for the usectl deployment platform"
arch=('x86_64' 'aarch64')
url="https://github.com/syst3mctl/usectl-cli"
license=('MIT')
depends=('glibc')
source_x86_64=("${url}/releases/download/v${pkgver}/usectl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/usectl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3ae2dce52075f74cc525c59b3358e38333eaf33d987af311834d05eb7975b882')
sha256sums_aarch64=('1138389119341f08ac669a5b474d18457a0bfb32981f9f4d24d3263d06003247')
package() {
  install -Dm755 usectl "$pkgdir/usr/bin/usectl"
}
