# Maintainer: robertfoster
# Contributor: Tobias Luther <tobias [at] tonstrom [dot] de>

pkgname=idjc-git
pkgver=0.9.12.r3.3d37a4f
pkgrel=1
pkgdesc="Powerful client for individuals interested in streaming live radio shows"
url='https://idjc.sourceforge.io/'
license=('GPL-2.0-or-later')
arch=('x86_64')
depends=(
  'ffmpeg'
  'flac'
  'glib2'
  'glibc'
  'gtk3'
  'jack'
  'lame'
  'libebur128'
  'libogg'
  'libsamplerate'
  'libshout-idjc'
  'libsndfile'
  'libvorbis'
  'mpg123'
  'opus'
  'python'
  'python-dbus'
  'python-gobject'
  'python-mutagen'
  'speex'
  'twolame'
)
makedepends=('git' 'imagemagick' 'python-pygments')
optdepends=('python-mysqlclient: Ampache and Prokyon 3 support'
  'python-irc: IRC notification support')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=('idjc::git+https://git.code.sf.net/p/idjc/code')

pkgver() {
  cd "${srcdir}/${pkgname%-git}"
  git describe --long --tags | sed 's/\([^-]*-\)g/r\1/;s/-/./g'
}

build() {
  cd "${srcdir}/${pkgname%-git}"

  ./bootstrap
  ./configure \
    --prefix=/usr \
    --libexecdir=/usr/lib \
    --disable-static
  make
}

package() {
  cd "${srcdir}/${pkgname%-git}"

  # As (fake)root, upstream collects the git build info through su, which can't
  # work in fakeroot. Overriding WHOAMI selects the plain git path.
  make WHOAMI=builder DESTDIR="${pkgdir}" install
}

sha256sums=('SKIP')
