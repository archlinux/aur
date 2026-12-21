pkgname=battery-control-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Monitor and control batteries, BMSes and power stations'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/battery-control'
license=('GPL-3.0-or-later')
depends=('dbus' 'gcc-libs' 'glibc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'systemd-libs' 'vulkan-icd-loader' 'wayland')
provides=('battery-control')
conflicts=('battery-control')
options=('!debug')
_asset=battery-control
source_x86_64=("$_asset-$pkgver-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/battery-control/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-$pkgver-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/battery-control/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4ae941734a9053b74e82db8c5163f0ea887efd9b0143490cf1872a302e3fd6bc')
sha256sums_aarch64=('749161d6d976c38b58cc1794b77ebb5002525574de59537e91292d13c3fcc387')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 battery-control "$pkgdir/usr/bin/battery-control"
    install -Dm644 60-battery-control.rules "$pkgdir/usr/lib/udev/rules.d/60-battery-control.rules"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
