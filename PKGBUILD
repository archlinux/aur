# Maintainer: ALIBI Ghazi <123127137+GhaziAlibi@users.noreply.github.com>
pkgname=deskstream-bin
pkgver=0.1.11
pkgrel=1
pkgdesc='Share your screen to a browser at a high frame rate, through your own server (ready-built)'
arch=('x86_64')
url='https://github.com/GhaziAlibi/Deskstream'
license=('MIT')
depends=('ffmpeg' 'glibc' 'libdrm' 'libgcc' 'libpipewire' 'libva' 'opus' 'pipewire' 'sdl3')
optdepends=('xdg-desktop-portal: capture the screen on Wayland, with the backend of your desktop'
            'xdg-utils: open another machine with "deskstream view"')
provides=("deskstream=$pkgver")
conflicts=('deskstream')
options=('!strip' '!debug')
source=("deskstream-$pkgver-arch-x86_64.tar.gz::$url/releases/download/v$pkgver/deskstream-linux-arch-x86_64.tar.gz")
sha256sums=('379c5a76f112d1a4a051c1b13e2499016babf72789040a2a07ee8f2e2da03d4e')

package() {
  cd deskstream-linux-arch-x86_64
  install -Dm755 deskstream deskstream-view -t "$pkgdir/usr/bin/"
  sed 's|/usr/local/bin/|/usr/bin/|; /^# systemd user unit/d' deskstream.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/deskstream.service"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
