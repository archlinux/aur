pkgname=uac-launch-control-bin
pkgver=1.3.0
pkgrel=2
pkgdesc="A launcher for managing Doom mods and configurations"
arch=('x86_64')
url="https://github.com/mikkelrask/uaclaunchcontrol"
license=('MIT')
# Preserve the prebuilt Electron binaries and skip debug-symbol extraction.
options=('!strip' '!debug')

depends=('gtk3' 'nss' 'libxss' 'libxtst' 'xdg-utils')

source=("$pkgname-$pkgver.tar.gz::https://github.com/mikkelrask/uaclaunchcontrol/releases/download/v$pkgver/uac-launch-control-$pkgver-linux-x64.tar.gz")
sha256sums=('9df40df8041f796829f30e0e91777a025cf0ef185af3ab9fea2b3668bb582454')

package() {
  install -dm755 "$pkgdir/opt/uac-launch-control"
  cp -r "$srcdir/uac-launch-control-$pkgver-linux-x64/"* "$pkgdir/opt/uac-launch-control/"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/uac-launch-control" <<EOF
#!/bin/bash
/opt/uac-launch-control/uac-launch-control "\$@"
EOF

  install -Dm644 "$pkgdir/opt/uac-launch-control/resources/app.asar.unpacked/resources/icon-128.png" \
    "$pkgdir/usr/share/pixmaps/uac-launch-control.png"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/uac-launch-control.desktop" <<EOF
[Desktop Entry]
Name=UAC Launch Control
Exec=uac-launch-control
Icon=uac-launch-control
Type=Application
Categories=Game;
EOF
}
