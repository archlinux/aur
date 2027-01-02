# Maintainer: MasketLP
pkgname=shan-shui-wallpaper-bin
_pkgname=shan-shui-wallpaper
pkgver=0.2.2
pkgrel=1
pkgdesc='Endless Chinese landscape painting that slowly scrolls across your Wayland desktop (release binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/EldinBegano/shan-shui-wallpaper'
license=('MIT')
depends=('glibc' 'libgcc')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!debug')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-linux.tar.gz")
sha256sums_x86_64=('b978d97bc5fed7303015a5398bdcff8712f793effd3ca33c7b2c72a4877608df')
sha256sums_aarch64=('09c62c3b1b9ec64d8012111cc152fe58c8b8dee667347317c4d72c290adcd013')

package() {
  cd "$_pkgname-$pkgver-$CARCH-linux"
  install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin/"
  install -Dm644 "$_pkgname.service" -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
