pkgname=lunahr
pkgver=2.3
pkgrel=2
pkgdesc="Heart rate monitor for VRChat OSC with Polar H10 (BLE) and Pulsoid support"
arch=('x86_64')
url="https://github.com/PetLucy/LunaHR-Linux"
license=('custom')

depends=(
  'python'
  'pyside6'
  'python-pyqtgraph'
  'python-bleak'
  'python-osc'
  'python-colorama'
  'python-websockets'
  'python-pypresence'
)

source=(https://github.com/PetLucy/LunaHR-Linux/archive/refs/tags/v${pkgver}.tar.gz)
sha256sums=('b378d8946666a210d291b87eac7139f5e936011d0b61b6d6593ef0e7c2b2368d')

package() {
  cd "$srcdir/LunaHR-Linux-${pkgver}"

  install -Dm644 lunahr.py "$pkgdir/usr/lib/lunahr/lunahr.py"
  install -Dm644 lunahr-tray-active.png "$pkgdir/usr/share/lunahr/lunahr-tray-active.png"
  install -Dm644 lunahr-tray-inactive.png "$pkgdir/usr/share/lunahr/lunahr-tray-inactive.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/lunahr" <<'EOF'
#!/usr/bin/env bash
exec /usr/bin/python3 /usr/lib/lunahr/lunahr.py "$@"
EOF

  install -Dm644 lunahr.desktop "$pkgdir/usr/share/applications/lunahr.desktop"
  install -Dm644 lunahr.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/lunahr.png"
}

