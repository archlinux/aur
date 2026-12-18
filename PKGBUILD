# Maintainer: Ismaïl Bahloul <i.bahloul01@gmail.com>
pkgname=omenctl
pkgver=0.15.0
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
sha256sums=('bc496d250df9954b40132c61b8f4cb58958f287a05e2ba7225e58f663f470c02')

check() {
  cd "$pkgname-$pkgver"
  python3 test-failpaths.py
  python3 test-boards.py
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
