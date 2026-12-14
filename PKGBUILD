# Maintainer: cagedbird043 <cagedbird043@gmail.com>
pkgname=nvrm-abi-data
pkgver=20261214
pkgrel=1
pkgdesc='Measured NVIDIA open kernel module ABI mappings for nvrm clients'
arch=('any')
url='https://github.com/cagedbird043/nvrm'
license=('MIT')
_rev=221a53c5d959794b3113c08d7207c48641777bc3
_raw=https://raw.githubusercontent.com/cagedbird043/nvrm/$_rev
source=("abi-$_rev.map::$_raw/tools/abi.map" "LICENSE-$_rev::$_raw/LICENSE")
sha256sums=('a48ed0af618bc1c7e93aae00ed58375ea7576e7a66b1857ddc89ae82a815f828'
            'f141364dc87c204722d4089d8088ebad4f77dfec2e0fec59ed1ba8ed23cfe999')

package() {
  install -Dm644 "abi-$_rev.map" "$pkgdir/usr/share/nvrm/abi.map"
  install -Dm644 "LICENSE-$_rev" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
