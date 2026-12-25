pkgname=cmdchamp
pkgver=2.0.8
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
sha256sums=('979faea504b6e9e06c0d4da3530988bd9c5ea1315e0b5315f807a445b7aa06ce')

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
