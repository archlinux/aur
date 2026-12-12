# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Vain <aurmaint1 on host: uninformativ dot de>

_name=asciiworld
pkgname="${_name}-git"
epoch=1
pkgver=25.01.r0.gbe0d129
pkgrel=1
pkgdesc="ASCII world map and tools"
arch=('i686' 'x86_64')
url="https://uninformativ.de/git/${_name}"
license=('MIT')
depends=('gd' 'shapelib')
makedepends=('git')
optdepends=('curl: Retrieving various data'
            'python: Additional tools, e.g. satellite tracking'
            'python-geographiclib: Geographic calculations, used by tools'
            'python-pyephem: Calculating satellite positions'
            'python-maxminddb: Reading GeoIP databases'
            'geoip-database-extra: An actual GeoIP database'
            'ncurses: For tput')
provides=("${_name}")
conflicts=("${_name}")

source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/${_name}"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/${_name}"
  make DEFAULT_MAP=/usr/share/"${_name}"/ne_110m_land.shp
}

package() {
  cd "$srcdir/${_name}"
  make DESTDIR="$pkgdir" prefix="/usr" install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}

