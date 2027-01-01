# Maintainer: shiro <shiro@usagi.io>

pkgname=python-map2
pkgver=3.0.1
pkgrel=1
pkgdesc="Linux input remapping library"
url="https://github.com/shiro/map2"
arch=('x86_64' 'i686' 'aarch64')
license=('MIT')
# the wheels work with any CPython >= 3.10 (abi3) and bundle the libraries they need
depends=('python' 'xkeyboard-config')
makedepends=('python-installer')
_wheel_x86_64="map2-3.0.1-cp310-abi3-manylinux_2_34_x86_64.whl"
_wheel_i686="map2-3.0.1-cp310-abi3-manylinux_2_34_i686.whl"
_wheel_aarch64="map2-3.0.1-cp310-abi3-manylinux_2_34_aarch64.whl"
source_x86_64=("$url/releases/download/$pkgver/$_wheel_x86_64")
source_i686=("$url/releases/download/$pkgver/$_wheel_i686")
source_aarch64=("$url/releases/download/$pkgver/$_wheel_aarch64")
noextract=("$_wheel_x86_64" "$_wheel_i686" "$_wheel_aarch64")
sha256sums_x86_64=('df0e448a9f5fe1fd8046f2a7e42f9fe9fc21b36568bad1d095429297dec8661c')
sha256sums_i686=('f500a8fb92d1fdffbf011b4b2ecbab09eb4086615ed2fba014c60ea471bd6901')
sha256sums_aarch64=('d0bffa9a460f52621f752c2806419b6d1d478075bdfb6f69721d119da33973e9')

package() {
  cd "$srcdir"
  local wheel="_wheel_$CARCH"
  python -m installer --destdir="$pkgdir" "${!wheel}"
  install -Dm644 "$pkgdir"/usr/lib/python*/site-packages/map2-"$pkgver".dist-info/licenses/LICENSE \
    -t "$pkgdir/usr/share/licenses/$pkgname/"
}
