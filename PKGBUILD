# Maintainer: Jozef Riha <jose1711 at gmail dot com>

pkgname=atorch-dl24p-git
_pkgname=aTorch-DL24P
pkgver=0.1.0.r98.g2fe7cd1
pkgrel=1
pkgdesc="Load Test Bench & Viewer - control and data logging for the aTorch DL24P electronic load"
url="https://github.com/jose1711/aTorch-DL24P"
license=('MIT')
arch=('any')
depends=('python' 'pyside6' 'qt6-webengine' 'python-pyqtgraph' 'python-pyserial'
         'python-numpy' 'python-pandas' 'python-hidapi' 'python-matplotlib'
         'python-seaborn' 'python-plotly')
optdepends=('python-bleak: Bluetooth LE connection (DL24_BLE)')
makedepends=('git')
provides=('atorch-dl24p')
conflicts=('atorch-dl24p')
# Fork with the features not merged upstream (yet): pulse/cable/monitor tests, battery history, ...
source=("git+${url}.git#branch=all-features"
        atorch-dl24p.sh
        atorch-dl24p-viewer.sh
        atorch-dl24p.desktop
        atorch-dl24p-viewer.desktop
        atorch-dl24p-viewer.svg
        70-atorch-dl24p.rules
        LICENSE)
sha256sums=('SKIP'
            '66d2beff6090d567f773a27de83da6572a905d07ef0618d5bb3f3f069f4332c9'
            '4ecc22ea80f1aae26f30e2a6b6999d1979f6943131920e0d27f9e37974d73c0d'
            '407865bcb246a07a4781cc25fb64ba932722aedae2e7f90373a40c4d43294e3b'
            '80c5a8f1a209d11175fb35690da8e3c4132fc697129a7a27edf8b7ab8aed1c73'
            'be6c6fc96932040370555d7f7e70dd99fded6b55c18ce7ff85e725fdc5ec07c3'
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
  # match windows to their .desktop files (icon and name in the dash)
  sed -i '/app.setApplicationName("Load Test Bench")/a\    app.setDesktopFileName("atorch-dl24p")' \
    load_test_bench/main.py
  sed -i '/app.setApplicationName("Load Test Viewer")/a\    app.setDesktopFileName("atorch-dl24p-viewer")' \
    load_test_bench/viewer/__main__.py
  grep -q 'setDesktopFileName("atorch-dl24p")' load_test_bench/main.py
  grep -q 'setDesktopFileName("atorch-dl24p-viewer")' load_test_bench/viewer/__main__.py
}

build() {
  cd "$_pkgname"
  python -m compileall -q load_test_bench
}

package() {
  cd "$_pkgname"
  install -d "$pkgdir/usr/lib/atorch-dl24p"
  cp -r load_test_bench resources "$pkgdir/usr/lib/atorch-dl24p/"
  install -Dm644 resources/icons/app_icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/atorch-dl24p.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

  cd "$srcdir"
  install -Dm755 atorch-dl24p.sh "$pkgdir/usr/bin/atorch-dl24p"
  install -Dm755 atorch-dl24p-viewer.sh "$pkgdir/usr/bin/atorch-dl24p-viewer"
  install -Dm644 -t "$pkgdir/usr/share/applications" atorch-dl24p.desktop atorch-dl24p-viewer.desktop
  install -Dm644 atorch-dl24p-viewer.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/atorch-dl24p-viewer.svg"
  # hidraw access for the logged-in user
  install -Dm644 -t "$pkgdir/usr/lib/udev/rules.d" 70-atorch-dl24p.rules
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
