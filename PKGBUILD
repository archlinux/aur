# Maintainer: robertfoster
# Contributor: Tobias Luther <tobias [at] tonstrom [dot] de>
# Contributor: GraveDigger
# Contributor: Gaetan Bisson <bisson@archlinux.org>

pkgname=idjc
pkgver=0.9.12 # renovate: datasource=git-tags depName=https://git.code.sf.net/p/idjc/code
pkgrel=2
pkgdesc='Powerful client for individuals interested in streaming live radio shows'
url='https://idjc.sourceforge.net/'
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
optdepends=('python-mysqlclient: Ampache and Prokyon 3 support'
  'python-irc: IRC notification support')
source=("https://downloads.sourceforge.net/${pkgname}/${pkgname}-${pkgver}.tar.gz")

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  ./configure \
    --prefix=/usr \
    --libexecdir=/usr/lib \
    --disable-static
  make
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install

  sed -i "s/Icon=\/usr\/share\/pixmaps\/${pkgname}.png/Icon=${pkgname}/g" \
    "${pkgdir}/usr/share/applications/${pkgname}.desktop"
}

sha256sums=('1c9e63285345efbdab0eae5930be9ecccf300fa133a71c079549dc6c1c0aec26')
