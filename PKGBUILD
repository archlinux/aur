# Maintainer: Nitin Shankar Madhu
pkgname=runecord-bin
pkgver=0.3.2
pkgrel=1
pkgdesc='Unofficial Discord client for Linux built on the Rune GPU UI (user-token client; may violate Discord ToS)'
arch=('x86_64')
url='https://github.com/chess10kp/runecord'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'dbus' 'systemd-libs' 'vulkan-icd-loader' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
optdepends=('gnome-keyring: store the login token in the system keyring'
            'kwallet: store the login token in the system keyring'
            'xdg-desktop-portal: attach files with the file picker (needs a FileChooser backend such as xdg-desktop-portal-gtk)'
            'gst-plugins-good: play video and audio link previews'
            'gst-plugins-base: play Ogg audio previews'
            'gst-libav: play H.264 video and AAC audio previews')
provides=('runecord')
conflicts=('runecord' 'runecord-git')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/runecord-$pkgver-x86_64-linux.tar.gz"
        'runecord.desktop'
        'runecord.svg')
sha256sums=('adad418009335c98736a3534e27a985d9e596bf2c5185e3e8df3ddfb2c0e8472'
            '236672ce6a071d3d6ee5cf7407aec8d9ca96b70abea66cbef38b859d386ec595'
            '5f6a44d988826c6fc7e11d290502d3eeb231663cc08735d3eafd596f568b8cea')

package() {
  cd "runecord-$pkgver-x86_64"
  install -Dm755 runecord "$pkgdir/usr/bin/runecord"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/runecord.desktop" "$pkgdir/usr/share/applications/runecord.desktop"
  install -Dm644 "$srcdir/runecord.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/runecord.svg"
}
