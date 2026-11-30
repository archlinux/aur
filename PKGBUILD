# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Javier Tia <floss@jetm.me>

_name=ytcui
pkgname="${_name}"
pkgver=5.0.4
pkgrel=3
pkgdesc='A lightweight terminal-based YouTube client written in C++'
arch=('x86_64')
url="https://github.com/MilkmanAbi/${_name}"
license=('MIT')
conflicts=("${_name}-git" "${_name}-bin")
depends=(yt-dlp ncurses mpv curl libsixel)
makedepends=(git cmake)
optdepends=('chafa: thumbnail rendering on non-sixel terminals')

source=("${_name}::git+${url}.git#tag=v${pkgver}")
b2sums=('SKIP')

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
