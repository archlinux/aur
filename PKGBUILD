# Maintainer: nyrda <nyrda@keymasq.tools>

# Scuffle built from its release archive with Arch's Python, PySide6 and umu-launcher.
# scuffle-bin has the same app from the release AppImage, without building the bridge.
# The CI of github.com/nyrda/scuffle publishes this file from packaging/aur. It sets pkgver
# to the release, sha256sums to its archive, and pkgrel.

pkgname=scuffle
pkgver=0.3.5
pkgrel=1
pkgdesc='Install, update and launch the public World of Warcraft clients without Battle.net'
arch=(x86_64)
url='https://github.com/nyrda/scuffle'
license=(MIT)
depends=(pyside6 python python-jeepney qt6-svg qt6-webengine umu-launcher util-linux)
optdepends=(
  'gamemode: GameMode support'
  'gamescope: Gamescope wrapper'
  'mangohud: MangoHud overlay'
  'steam: Proton builds and Steam shortcuts'
)
makedepends=(mingw-w64-gcc python-build python-installer python-setuptools python-wheel)
source=("scuffle-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('518724746c18709cdf75e5cad129488390b39f08f57e0f14dd9e8ffe60cdba81')

build() {
  cd "scuffle-$pkgver"
  x86_64-w64-mingw32-gcc -Os -Wall -Wextra -Werror -mwindows -static \
    bridge/auth_bridge.c bridge/device_id.c \
    -o wow_auth_bridge.exe -lcrypt32 -ladvapi32 -liphlpapi -lshell32
  python -m build --wheel --no-isolation
}

package() {
  cd "scuffle-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 wow_auth_bridge.exe "$pkgdir/usr/lib/scuffle/wow_auth_bridge.exe"
  # Set SCUFFLE_BRIDGE and clear any inherited APPIMAGE so shortcuts and updates stay with pacman.
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/scuffle" <<'EOF'
#!/usr/bin/python
import os
import sys
from scuffle.cli import entrypoint

os.environ.pop('APPIMAGE', None)
os.environ['SCUFFLE_EXEC'] = '/usr/bin/scuffle'
os.environ.setdefault('SCUFFLE_BRIDGE', '/usr/lib/scuffle/wow_auth_bridge.exe')
sys.exit(entrypoint())
EOF
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/scuffle.desktop" <<'EOF'
[Desktop Entry]
Categories=Game;
Comment=Install, update and launch the public World of Warcraft clients
Exec=/usr/bin/scuffle
Icon=scuffle
Name=Scuffle
StartupWMClass=scuffle
Type=Application
EOF
  install -Dm644 src/scuffle/ui/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/scuffle.svg"
  for size in 16 22 24; do
    install -Dm644 src/scuffle/ui/icon-small.svg "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/scuffle.svg"
  done
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
