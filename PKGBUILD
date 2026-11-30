# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Javier Tia <floss@jetm.me>

_name=ytcui
pkgname="${_name}-git"
pkgver=5.0.4.r3.g1c04a5b
pkgrel=1
pkgdesc='A lightweight terminal-based YouTube client written in C++'
arch=('x86_64')
url="https://github.com/MilkmanAbi/${_name}"
license=('MIT')
provides=("${_name}")
conflicts=("${_name}" "${_name}-bin")
depends=(yt-dlp ncurses mpv curl libsixel)
makedepends=(git cmake)
optdepends=('chafa: thumbnail rendering on non-sixel terminals')

source=("${_name}::git+${url}.git")
b2sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_name}"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "${srcdir}/${_name}"
  make BACKEND=ytdlp SIXEL=libsixel
}

package() {
  cd "${srcdir}/${_name}"
  make DESTDIR="${pkgdir}/" PREFIX="/usr" install
  # The VERSION file is only consumed at build time
  rm -r "${pkgdir}/usr/share/${_name}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
