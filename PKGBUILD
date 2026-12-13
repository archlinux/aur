# Maintainer: Vee Satayamas <veerpub@pm.me>

pkgname=hat-mae-ramphueng
pkgver=0.0.1
pkgrel=1
pkgdesc='Although Hat-Mae-Ramphuang is not affiliated with LY Corporation, it installs LINE on Wine.'
arch=(x86_64)
url=https://github.com/veer66/hat-mae-ramphueng
license=(BSD-2-Clause)
depends=(
  wine
  wget
  openssl
  osslsigncode
)
source=(${pkgname}-${pkgver}.tar.gz::$url/archive/v${pkgver}.tar.gz)
sha256sums=(4e24ecae896215936039470571811fc25e6e440de99b40a2aff5629050b4b0e3)

package() {
  cd $pkgname-$pkgver
  install -Dm0755 -t "$pkgdir/usr/bin" "hat-mae-ramphueng.sh"
}
