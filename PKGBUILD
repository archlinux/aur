# Maintainer: YSTYLE <lxy5266@live.com>

pkgname=cjvs-bin
pkgver=0.4.3
pkgrel=1
pkgdesc="仓颉Cangjie版本切换工具"
arch=('x86_64')
url="https://github.com/ystyle/cjvs"
license=('MulanPSL2')
depends=('openssl')
provides=('cjvs')
conflicts=('cjvs')
source=("https://github.com/ystyle/cjvs/releases/download/v${pkgver}/cjvs_v${pkgver}_linux_amd64.zip")
sha256sums=('b0a12924df74fb8ddcadd05edbed098f73674ed4066dc50695e01e4900ffcec7')

package() {
  install -Dm755 cjvs "$pkgdir/usr/bin/cjvs"
}
