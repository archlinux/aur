# Maintainer: YSTYLE <lxy5266@live.com>

pkgname=cjvs-bin
pkgver=0.4.5
pkgrel=1
pkgdesc="仓颉Cangjie版本切换工具"
arch=('x86_64')
url="https://github.com/ystyle/cjvs"
license=('MulanPSL2')
depends=('openssl')
provides=('cjvs')
conflicts=('cjvs')
source=("https://github.com/ystyle/cjvs/releases/download/v${pkgver}/cjvs_v${pkgver}_linux_amd64.zip")
sha256sums=('e924a021b053e1bef7cbd7044d323b47515cc01959ce3d00be3d52a15ce2d5e5')

package() {
  install -Dm755 cjvs "$pkgdir/usr/bin/cjvs"
}
