# Maintainer: webstriiix <https://github.com/webstriiix>

pkgname=cli-adventure-sheet-bin
_name=cli_adventure_sheet
pkgver=0.8.1
pkgrel=1
pkgdesc='Terminal character sheets for fifth edition games (client for a self-hosted server)'
arch=('x86_64')
url='https://github.com/webstriiix/cli_adventure_sheet'
license=('LicenseRef-custom')
depends=('glibc' 'libgcc')
provides=("cli-adventure-sheet=$pkgver")
conflicts=('cli-adventure-sheet')
options=('!debug')
source=("$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-linux.tar.gz")
sha256sums=('2a7e0126b1e7b32e7a00ea072f94c41637af264fb3b0726db62fffdd80d49502')

package() {
  cd "$_name-$pkgver"
  install -Dm755 "$_name" "$pkgdir/usr/bin/$_name"
  ln -s "$_name" "$pkgdir/usr/bin/cli-adventure-sheet"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE THIRD-PARTY-LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
