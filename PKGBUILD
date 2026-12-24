pkgname=cmdchamp
pkgver=2.0.6
pkgrel=1
pkgdesc='learn the shell, C and the big CLI tools by typing real commands'
arch=('any')
url='https://github.com/mellen9999/cmdchamp'
license=('MIT')
depends=('bash' 'coreutils' 'gawk')
optdepends=('bubblewrap: run answers behind a wall (strongly recommended)'
            'gcc: the c track'
            'vi: the editor the c track teaches'
            'python: the tools track lab')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('7b4fa66918f38b64d27fad083af6ccda7367f2f8ab9a5b2e4b3d6b4377eb6b7c')

check() {
  cd "$pkgname-$pkgver"
  ./test quick
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/share/cmdchamp"
  tar cf - --exclude=PKGBUILD --exclude=.SRCINFO --exclude=.github --exclude='.git*' \
    --exclude=Makefile --exclude=install.sh --exclude=push --exclude=test . \
    | tar xf - -C "$pkgdir/usr/share/cmdchamp"
  echo "$pkgver" > "$pkgdir/usr/share/cmdchamp/VERSION"
  install -Dm755 wrapper "$pkgdir/usr/bin/cmdchamp"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
