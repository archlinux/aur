# Maintainer: kugland <kugland at gmail dot com>

pkgname=rename.pl
_name=rpl
pkgver=3.4.0
pkgrel=1
pkgdesc='Rename files using Perl expressions (rpl, formerly rename.pl)'
arch=('any')
url='https://github.com/kugland/rpl'
license=('MIT')
depends=('perl>=5.36')
optdepends=('perl-text-unidecode: unidecode expression and utility')
checkdepends=('perl-test-exception' 'perl-text-unidecode')
# The unrelated AUR package rpl (a text replacement tool) also installs /usr/bin/rpl.
conflicts=('rpl')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d109d4dc9988b936ea6c6117ec2b83ae1e088ae7b60db3e5a0135972796829d3')

check() {
  cd "$_name-$pkgver"
  LC_ALL=C.UTF-8 /usr/bin/core_perl/prove rpl.t
}

package() {
  cd "$_name-$pkgver"
  install -Dm755 rpl "$pkgdir/usr/bin/rpl"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
