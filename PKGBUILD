# Maintainer: Jozef Riha <jose1711 at gmail dot com>

pkgname=atorch-dl24p-git
_pkgname=aTorch-DL24P
pkgver=0.1.0.r83.g6eead4c
pkgrel=1
pkgdesc="Load Test Bench & Viewer - control and data logging for the aTorch DL24P electronic load"
url="https://github.com/nevetssf/aTorch-DL24P"
license=('MIT')
arch=('any')
depends=('python' 'pyside6' 'qt6-webengine' 'python-pyqtgraph' 'python-pyserial'
         'python-numpy' 'python-pandas' 'python-hidapi' 'python-matplotlib'
         'python-seaborn' 'python-plotly')
makedepends=('git')
provides=('atorch-dl24p')
conflicts=('atorch-dl24p')
source=("git+${url}.git"
        atorch-dl24p.sh
        atorch-dl24p-viewer.sh
        atorch-dl24p.desktop
        atorch-dl24p-viewer.desktop
        70-atorch-dl24p.rules
        LICENSE)
sha256sums=('SKIP'
            '66d2beff6090d567f773a27de83da6572a905d07ef0618d5bb3f3f069f4332c9'
            '4ecc22ea80f1aae26f30e2a6b6999d1979f6943131920e0d27f9e37974d73c0d'
            '194ad1cd04797752dafb6aa25748727f9be15fc892dd3efa3211838ab6ad6a52'
            'bb138cb76089427f58ca2414315f4cd6e1229cd8728efa62e64cd45f04620016'
            'fe683664eee99c14139b19e179e0fae596b1750f03e23ba6334b0942bc2da78c'
            '6b523b9a10f8bce2a2e0a4f969a7cc9c0e94ac3192550b6cc2666e982daf6269')

pkgver() {
  cd "$_pkgname"
  printf "0.1.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  # debug logs are written next to the sources by default (/usr/lib is not writable)
  sed -i 's|Path(__file__).resolve().parent.parent.parent / "debug.log"|Path.home() / ".cache" / "atorch-dl24p-debug.log"|' \
    load_test_bench/gui/main_window.py
  sed -i 's|Path(__file__).parent.parent.parent / "viewer_debug.log"|Path.home() / ".cache" / "atorch-dl24p-viewer-debug.log"|' \
    load_test_bench/viewer/main_window.py
  grep -q 'atorch-dl24p-debug.log' load_test_bench/gui/main_window.py
  grep -q 'atorch-dl24p-viewer-debug.log' load_test_bench/viewer/main_window.py
}

build() {
  cd "$_pkgname"
  python -m compileall -q load_test_bench
}

package() {
  cd "$_pkgname"
  install -d "$pkgdir/usr/lib/atorch-dl24p"
  cp -r load_test_bench resources "$pkgdir/usr/lib/atorch-dl24p/"
  install -Dm644 resources/icons/app_icon.png "$pkgdir/usr/share/pixmaps/atorch-dl24p.png"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

  cd "$srcdir"
  install -Dm755 atorch-dl24p.sh "$pkgdir/usr/bin/atorch-dl24p"
  install -Dm755 atorch-dl24p-viewer.sh "$pkgdir/usr/bin/atorch-dl24p-viewer"
  install -Dm644 -t "$pkgdir/usr/share/applications" atorch-dl24p.desktop atorch-dl24p-viewer.desktop
  # hidraw access for the logged-in user
  install -Dm644 -t "$pkgdir/usr/lib/udev/rules.d" 70-atorch-dl24p.rules
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
