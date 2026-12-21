# Maintainer: Nitin Shankar Madhu
pkgname=runecord-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Unofficial Discord client for Linux built on the Rune GPU UI (user-token client; may violate Discord ToS)'
arch=('x86_64')
url='https://github.com/chess10kp/runecord'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'dbus' 'systemd-libs' 'vulkan-icd-loader' 'libxkbcommon' 'wayland')
optdepends=('gnome-keyring: store the login token in the system keyring'
            'kwallet: store the login token in the system keyring')
provides=('runecord')
conflicts=('runecord' 'runecord-git')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/runecord-$pkgver-x86_64-linux.tar.gz")
sha256sums=('7500603694e15c3c00180e56251dc7f32aeb240fe006a85f9fb50c55d527ebc6')

package() {
  cd "runecord-$pkgver-x86_64"
  install -Dm755 runecord "$pkgdir/usr/bin/runecord"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
