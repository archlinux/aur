# Maintainer: cagedbird043 <cagedbird043@gmail.com>
pkgname=nvrm-abi-data
pkgver=20261224
pkgrel=1
pkgdesc='Measured NVIDIA open kernel module ABI mappings for nvrm clients'
arch=('any')
url='https://github.com/cagedbird043/nvrm'
license=('MIT')
_rev=798e6ba0e95192d79deeb24a2eb01558eea5f7bd
_raw=https://raw.githubusercontent.com/cagedbird043/nvrm/$_rev
source=("abi-$_rev.map::$_raw/tools/abi.map" "LICENSE-$_rev::$_raw/LICENSE")
sha256sums=('e64abdd48f0102845c656896f7e0cfb4606d0fee9b973da2a1e76cfe86563d65'
            'f141364dc87c204722d4089d8088ebad4f77dfec2e0fec59ed1ba8ed23cfe999')

package() {
  install -Dm644 "abi-$_rev.map" "$pkgdir/usr/share/nvrm/abi.map"
  install -Dm644 "LICENSE-$_rev" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
