# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: SClause <arch at sclause dot net>

_name=grandorgue
pkgname="$_name"
_version=3.17.3
_build=1
pkgver="${_version}.${_build}"
pkgrel=4
pkgdesc="Virtual Pipe Organ Software"
arch=('i686' 'x86_64')
url="https://github.com/GrandOrgue/$_name"
license=('GPL-2.0-or-later')
conflicts=("${_name}-git" "${_name}-bin")
depends=(wxwidgets-gtk3 wavpack fftw jack rtmidi rtaudio portaudio zita-convolver yaml-cpp cpptrace)
makedepends=(git cmake docbook-xsl imagemagick inkscape)

source=(
  "git+$url.git#tag=${_version}-${_build}"
  'cmake-optimization-fixes.patch'
)
sha256sums=('d4f4847d3be10ed1f5d03f85d91380656619f82c3fad98e822e8deb330d85368'
            'b1e7c96328456ec42bc14437bbb1b7bde1cd92cde63bb84a325e9c30d01e0951')
options=(!debug)

prepare() {
  cd "$_name"

  git submodule init
  git submodule update

  patch -p1 -i ../cmake-optimization-fixes.patch
}

build() {
  cd "$_name"

  cmake -B build \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DRELEASE_FLAG=On -DGO_SPLIT_DEBUG_SYMBOLS=On \
    -DUSE_INTERNAL_CPPTRACE=Off \
    -DUSE_INTERNAL_RTAUDIO=Off \
    -DUSE_INTERNAL_PORTAUDIO=Off \
    -DUSE_INTERNAL_ZITACONVOLVER=Off \
    -DBUILD_VERSION=${_build}

  cmake --build build
}

package() {
  cd "$_name"

  DESTDIR="$pkgdir" cmake --install build
}

