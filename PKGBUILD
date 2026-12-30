# Maintainer: YSTYLE <lxy5266@live.com>

pkgname=cjvs-bin
pkgver=0.4.4
pkgrel=1
pkgdesc="仓颉Cangjie版本切换工具"
arch=('x86_64')
url="https://github.com/ystyle/cjvs"
license=('MulanPSL2')
depends=('openssl')
provides=('cjvs')
conflicts=('cjvs')
source=("https://github.com/ystyle/cjvs/releases/download/v${pkgver}/cjvs_v${pkgver}_linux_amd64.zip")
sha256sums=('6ddbe716df528d05225ee717a87e374342f5cc430c02461d6efbc7c060b9303c')

package() {
  install -Dm755 cjvs "$pkgdir/usr/bin/cjvs"
}
