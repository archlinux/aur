# Contributor: Asuka Minato <asukaminato at nyan dot eu dot org>
# Maintainer: tee < teeaur at duck dot com >
pkgname=ecode-bin
pkgver=0.9.0
pkgrel=2
pkgdesc="Lightweight multi-platform code editor designed for modern hardware with a focus on responsiveness and performance"
url="https://github.com/SpartanJ/ecode"
license=(MIT)
arch=(x86_64)
depends=(glibc bash libelf libglvnd hicolor-icon-theme sdl2)
provides=(ecode)
conflicts=(ecode)
source=("$url/raw/ecode-$pkgver/LICENSE")
source_x86_64=("ecode-$pkgver-$pkgrel.tgz::$url/releases/download/ecode-$pkgver/ecode-linux-$pkgver-$arch.tar.gz")
sha256sums=('SKIP')
sha256sums_x86_64=('8683b4542d409c01e7abb1d38d3a33001bbbdf250a5d4ce5bedd1da89ca45db7')

package() {
  install -Dm755 ecode/{ecode,ecode.bin} -t "$pkgdir/opt/$pkgname/"
  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$pkgname/ecode" -t "$pkgdir/usr/bin"
  cp -a ecode/{libs,assets} "$pkgdir/opt/$pkgname/"
  install -Dm644 ecode/ecode.desktop -t "$pkgdir"/usr/share/applications/
  install -Dm644 ecode/ecode.png -t "$pkgdir"/usr/share/icons/hicolor/256x256/apps/
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
