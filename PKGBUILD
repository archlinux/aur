pkgname=lectic-bin
pkgver=0.0.4
pkgrel=1
pkgdesc='unixy LLM toolbox'
arch=('x86_64' 'aarch64')
url='https://github.com/gleachkr/Lectic'
license=('MIT')
depends=('glibc' 'gcc-libs')
source_x86_64=(
  "lectic-v0.0.4-linux-x86_64.tar.gz::https://github.com/gleachkr/Lectic/releases/download/v0.0.4/lectic-v0.0.4-linux-x86_64.tar.gz"
)
source_aarch64=(
  "lectic-v0.0.4-linux-aarch64.tar.gz::https://github.com/gleachkr/Lectic/releases/download/v0.0.4/lectic-v0.0.4-linux-aarch64.tar.gz"
)
sha256sums_x86_64=('0ed0954ce56444d6b00e9a6fe19adf2cb42985845d7c69940385958357dd41ff')
sha256sums_aarch64=('13fabff0c5d7e57242cf688938946db00854202d53deb9523290319368117b2d')

package() {
  install -Dm755 "${srcdir}/lectic" "${pkgdir}/usr/bin/lectic"
}
