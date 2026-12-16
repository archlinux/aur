# Maintainer: Ismaïl Bahloul <i.bahloul01@gmail.com>
pkgname=omenctl-git
pkgver=r47.33b1e9e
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
provides=('omenctl')
conflicts=('omenctl' 'omenctl-bin')
install="$pkgname.install"
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

check() {
  cd "$pkgname"
  python3 test-failpaths.py
  python3 test-boards.py
  python3 test-render.py
  python3 test-profile.py
  python3 test-windows.py
  python3 test-winrt.py
}

package() {
  cd "$pkgname"
  PREFIX=/usr DESTDIR="$pkgdir" ./install.sh
  install -Dm644 README.md "$pkgdir/usr/share/doc/omenctl/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/omenctl/LICENSE"
}
