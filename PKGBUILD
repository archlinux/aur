# Maintainer: Nitin Shankar Madhu
pkgname=runecord-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Unofficial Discord client for Linux built on the Rune GPU UI (user-token client; may violate Discord ToS)'
arch=('x86_64')
url='https://github.com/chess10kp/runecord'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'dbus' 'systemd-libs' 'vulkan-icd-loader' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
optdepends=('gnome-keyring: store the login token in the system keyring'
            'kwallet: store the login token in the system keyring')
provides=('runecord')
conflicts=('runecord' 'runecord-git')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/runecord-$pkgver-x86_64-linux.tar.gz"
        'runecord.desktop'
        'runecord.svg')
sha256sums=('44732810c37222b8d62c158050cfac073bcf2709e601587f3ca6e3ac073dfedb'
            '236672ce6a071d3d6ee5cf7407aec8d9ca96b70abea66cbef38b859d386ec595'
            '7cbd457d62a4d0830f08c05bbb2db7834f56c5c299e9dcfba62edcd7e6513f4d')

package() {
  cd "runecord-$pkgver-x86_64"
  install -Dm755 runecord "$pkgdir/usr/bin/runecord"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/runecord.desktop" "$pkgdir/usr/share/applications/runecord.desktop"
  install -Dm644 "$srcdir/runecord.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/runecord.svg"
}
