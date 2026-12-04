# Maintainer: Ismaïl Bahloul <i.bahloul01@gmail.com>
pkgname=omenctl-git
pkgver=r17.b3d26ff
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

package() {
  cd "$pkgname"
  install -Dm755 omenctl.py "$pkgdir/usr/bin/omenctl"
  install -Dm755 omenctl-run.sh "$pkgdir/usr/bin/omenctl-run.sh"
  install -Dm755 omenctl-tui "$pkgdir/usr/bin/omenctl-tui"
  install -Dm644 omenctl.service "$pkgdir/usr/lib/systemd/system/omenctl.service"
  install -Dm644 omenctl.desktop "$pkgdir/usr/share/applications/omenctl.desktop"
  install -Dm644 icons/hicolor/scalable/apps/omenctl.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/omenctl.svg"
  sed -i 's|/usr/local/bin|/usr/bin|g' \
    "$pkgdir/usr/bin/omenctl-run.sh" \
    "$pkgdir/usr/lib/systemd/system/omenctl.service"
  install -Dm644 README.md "$pkgdir/usr/share/doc/omenctl/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/omenctl/LICENSE"
}
