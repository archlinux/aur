# Maintainer: Ismaïl Bahloul <i.bahloul01@gmail.com>
pkgname=omenctl
pkgver=0.9.0
pkgrel=1
pkgdesc="Fans and power for HP OMEN laptops (fan control verified on 88D2; power/monitoring portable)"
arch=('any')
url="https://github.com/ismail-bahloul/omenctl"
license=('MIT')
depends=('python')
optdepends=(
  'ryzenadj: CPU power limits'
  'ryzen_smu-dkms: SMU PM table'
  'nvidia-utils: dGPU clock lock'
  'iw: WiFi power save'
)
conflicts=('omenctl-git' 'omenctl-bin')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('581ef3dfdadbc1dedbe103ed39771b39394373bbd28aedd807b0b0544de26ec7')

check() {
  cd "$pkgname-$pkgver"
  python3 test-failpaths.py
  python3 test-render.py
  python3 test-profile.py
  python3 test-windows.py
  python3 test-winrt.py
}

package() {
  cd "$pkgname-$pkgver"
  PREFIX=/usr DESTDIR="$pkgdir" ./install.sh
  install -Dm644 README.md "$pkgdir/usr/share/doc/omenctl/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/omenctl/LICENSE"
}
