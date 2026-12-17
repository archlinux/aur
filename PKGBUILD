pkgname=crane-gps-watch-git
_pkgname=crane_gps_watch
pkgver=20261217
pkgrel=1
pkgdesc="Linux client for Crane gps watch (from Aldi or Hofer). It reads from the watch and writes to '.tcx', Garmin Training Center file."
arch=('any')
url="https://github.com/mru00/crane_gps_watch"
source=("git+https://github.com/mru00/crane_gps_watch.git"
        "epo_serial.patch")
license=('GPL')
depends=('libxml2')
makedepends=('git')
provides=('crane-gps-watch')
conflicts=('crane-gps-watch')
options=('!emptydirs')

pkgver() {
  cd "$srcdir/$_pkgname"
#  git log -1 --pretty=format:%cd --date=short | sed 's/-//g'
 echo $pkgver
}

prepare() {
  cd "$srcdir/$_pkgname"
  patch -p1 < $srcdir/epo_serial.patch 
}

package(){
  cd "$srcdir/$_pkgname"
  aclocal || return 1
  automake --add-missing || return 1
  ./configure --prefix=/usr || return 1
  make || return 1
  make DESTDIR="$pkgdir/" install
}
md5sums=('SKIP'
         '214964a4dd017b8aa2eda2d7fced5656')
