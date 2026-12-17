# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=voidlink-bin
_pkgname=voidlink
pkgver=1.1.1
pkgrel=1
pkgdesc="Keyboard-first Bluetooth manager for the terminal (TUI for BlueZ) - prebuilt binary"
arch=('x86_64' 'aarch64')
url="https://github.com/CPT-Dawn/VoidLink"
license=('MIT')
depends=('bluez' 'dbus' 'glibc' 'libgcc')
optdepends=('ttf-nerd-fonts-symbols-mono: device and status icons (or run with --no-nerd-font)'
            'pipewire-audio: connect Bluetooth headphones and speakers'
            'bluez-utils: bluetoothctl for troubleshooting')
provides=('voidlink')
conflicts=('voidlink')
install=voidlink.install
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-linux.tar.gz")
sha256sums_x86_64=('59f841b98b4296e8d4dd043f421759adf4d3c618a102526494343daa2711d253')
sha256sums_aarch64=('79f939d95d936f873178bd3c737f0665407df343f79ade5e7ae602f62402b365')

package() {
  cd "$_pkgname-$pkgver-$CARCH-linux"
  install -Dm755 voidlink "$pkgdir/usr/bin/voidlink"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 config.toml "$pkgdir/usr/share/doc/$pkgname/config.toml"
}
