# Maintainer: ALIBI Ghazi <123127137+GhaziAlibi@users.noreply.github.com>
pkgname=deskstream-bin
pkgver=0.1.33
pkgrel=1
pkgdesc='Share your screen to a browser at a high frame rate, through your own server (ready-built)'
arch=('x86_64')
url='https://github.com/GhaziAlibi/Deskstream'
license=('MIT')
depends=('ffmpeg' 'glibc' 'libdrm' 'libgcc' 'libglvnd' 'libpipewire' 'libva' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'opus' 'pipewire' 'wayland')
optdepends=('xdg-desktop-portal: capture the screen on Wayland, with the backend of your desktop'
            'xdg-utils: open another machine with "deskstream view", and links from the window'
            'deskstream-view: watch other computers without a browser'
            'polkit: share the login screen from the window')
provides=("deskstream=$pkgver")
conflicts=('deskstream')
options=('!strip' '!debug')
source=("deskstream-$pkgver-arch-x86_64.tar.gz::$url/releases/download/v$pkgver/deskstream-linux-arch-x86_64.tar.gz")
sha256sums=('6d161830e4254d7a1de7462bebb88c95b83957ef5dd36eb2ed6961ebfc2a940b')

package() {
  cd deskstream-linux-arch-x86_64
  install -Dm755 deskstream deskstream-ui -t "$pkgdir/usr/bin/"
  sed 's|/usr/local/bin/|/usr/bin/|; /^# systemd user unit/d' deskstream.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/deskstream.service"
  install -Dm644 deskstream.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 deskstream.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
