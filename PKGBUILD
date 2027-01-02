# Maintainer: ALIBI Ghazi <123127137+GhaziAlibi@users.noreply.github.com>
pkgname=deskstream-view-bin
pkgver=0.1.33
pkgrel=1
pkgdesc='Watch and control computers shared with Deskstream, in a window without a browser (ready-built)'
arch=('x86_64')
url='https://github.com/GhaziAlibi/Deskstream'
license=('MIT')
depends=('ffmpeg' 'glibc' 'libgcc' 'libva' 'opus' 'sdl3')
provides=("deskstream-view=$pkgver")
# Until 0.1.33, it was part of deskstream.
conflicts=('deskstream-view' 'deskstream<0.1.33')
options=('!strip' '!debug')
source=("deskstream-view-$pkgver-arch-x86_64.tar.gz::$url/releases/download/v$pkgver/deskstream-view-linux-arch-x86_64.tar.gz")
sha256sums=('934c55a9a046232cc372dfdaf2abd2955a8ab44685ba5cec321643d1d56c1398')

package() {
  cd deskstream-view-linux-arch-x86_64
  install -Dm755 deskstream-view -t "$pkgdir/usr/bin/"
  install -Dm644 deskstream-view.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 deskstream-view.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
