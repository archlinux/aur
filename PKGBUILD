# Maintainer: ALIBI Ghazi <123127137+GhaziAlibi@users.noreply.github.com>
pkgname=deskstream-bin
pkgver=0.1.18
pkgrel=1
pkgdesc='Share your screen to a browser at a high frame rate, through your own server (ready-built)'
arch=('x86_64')
url='https://github.com/GhaziAlibi/Deskstream'
license=('MIT')
depends=('ffmpeg' 'glibc' 'libdrm' 'libgcc' 'libglvnd' 'libpipewire' 'libva' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'opus' 'pipewire' 'sdl3' 'wayland')
optdepends=('xdg-desktop-portal: capture the screen on Wayland, with the backend of your desktop'
            'xdg-utils: open another machine with "deskstream view", and links from the window'
            'polkit: share the login screen from the window')
provides=("deskstream=$pkgver")
conflicts=('deskstream')
options=('!strip' '!debug')
source=("deskstream-$pkgver-arch-x86_64.tar.gz::$url/releases/download/v$pkgver/deskstream-linux-arch-x86_64.tar.gz")
sha256sums=('20f40aeeb68c2e6ce8144437f8badcacc80fed34d17bb2748d2f94560503ba19')

package() {
  cd deskstream-linux-arch-x86_64
  install -Dm755 deskstream deskstream-view deskstream-ui -t "$pkgdir/usr/bin/"
  sed 's|/usr/local/bin/|/usr/bin/|; /^# systemd user unit/d' deskstream.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/deskstream.service"
  install -Dm644 deskstream.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 deskstream.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
