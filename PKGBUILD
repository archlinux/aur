# Maintainer: shiro <shiro@usagi.io>

pkgname=python-map2
pkgver=3.0.0
pkgrel=1
pkgdesc="Linux input remapping library"
url="https://github.com/shiro/map2"
arch=('x86_64' 'i686' 'aarch64')
license=('MIT')
# the wheels work with any CPython >= 3.10 (abi3) and bundle the libraries they need
depends=('python' 'xkeyboard-config')
makedepends=('python-installer')
_wheel_x86_64="map2-3.0.0-cp310-abi3-manylinux_2_34_x86_64.whl"
_wheel_i686="map2-3.0.0-cp310-abi3-manylinux_2_34_i686.whl"
_wheel_aarch64="map2-3.0.0-cp310-abi3-manylinux_2_34_aarch64.whl"
source_x86_64=("$url/releases/download/$pkgver/$_wheel_x86_64")
source_i686=("$url/releases/download/$pkgver/$_wheel_i686")
source_aarch64=("$url/releases/download/$pkgver/$_wheel_aarch64")
noextract=("$_wheel_x86_64" "$_wheel_i686" "$_wheel_aarch64")
sha256sums_x86_64=('a498e608aecebf127daf02fd29ea56e3b1182e09342c4419b9244bdfb8b65141')
sha256sums_i686=('9fcb669ad646fecd7743335bb934c919a0434b837cd5cc9aaae3800bfff2570f')
sha256sums_aarch64=('7c671deb00fd178313711c19af3cd5ae50d213bcff7b728a34cfc8ae817b6a65')

package() {
  cd "$srcdir"
  local wheel="_wheel_$CARCH"
  python -m installer --destdir="$pkgdir" "${!wheel}"
  install -Dm644 "$pkgdir"/usr/lib/python*/site-packages/map2-"$pkgver".dist-info/licenses/LICENSE \
    -t "$pkgdir/usr/share/licenses/$pkgname/"
}
