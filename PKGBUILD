# Contributor: DonVla <donvla@users.sourceforge.net>
# Maintainer: Jenya Sovetkin <e dot sovetkin at gmail dot com>

pkgname=gt5
pkgver=1.5.0pre20111220.bzr29
pkgrel=1
pkgdesc="Reformats 'du'-output to HTML and displays it with a textbrowser like 'links'"
arch=('any')
url='https://gt5.sourceforge.net/'
license=('GPL-2.0-or-later')
depends=('awk' 'bash' 'bzip2' 'coreutils' 'grep' 'gzip' 'inetutils' 'sed')
optdepends=('links: browse the report'
            'elinks: browse the report'
            'lynx: browse the report'
            'w3m: browse the report')

# Launchpad trunk revision 29, archived by Debian.
_snapshot='1.5.0~20111220+bzr29'
source=("https://deb.debian.org/debian/pool/main/g/gt5/gt5_${_snapshot}.orig.tar.gz"
        'respect-command-line-options.patch'
        'correct-directory-summary.patch'
        'avoid-predictable-tempfile.patch')
sha256sums=('169b8d40881045c9f4402a12d6994cdfd0db87bf440a61e774b6f88dad68b2b6'
            '01d9aaf885b9cf6b471a07e5eb1e090da4a69e6d06f0a68fe58a81bfdf89b2a4'
            'b2246c31d1cbd276baa5bada7003bf909716339bc0fc9431504e0b29f15130f9'
            '19f7259cd0fb9fe842777afaf2fe678e5084bf14bbe7d99c4a2e1501c996281b')

prepare() {
  cd "$pkgname-$_snapshot"
  patch -Np1 -i "$srcdir/respect-command-line-options.patch"
  patch -Np1 -i "$srcdir/correct-directory-summary.patch"
  patch -Np1 -i "$srcdir/avoid-predictable-tempfile.patch"
}

package() {
  cd "$pkgname-$_snapshot"
  install -Dm755 gt5 "$pkgdir/usr/bin/gt5"
  install -Dm644 gt5.1 "$pkgdir/usr/share/man/man1/gt5.1"
}
