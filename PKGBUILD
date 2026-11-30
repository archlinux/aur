# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Javier Tia <floss@jetm.me>

pkgname=ytcui
pkgver=5.0.4
pkgrel=1
pkgdesc='A lightweight terminal-based YouTube client written in C++'
arch=('x86_64')
url="https://github.com/MilkmanAbi/${pkgname}"
license=('MIT')
conflicts=(ytcui-bin)
depends=(yt-dlp ncurses mpv curl libsixel)
makedepends=(git)
optdepends=('chafa: thumbnail rendering on non-sixel terminals')

source=("git+${url}.git")
b2sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  cat VERSION
}

build() {
  cd "${srcdir}/${pkgname}"
  make BACKEND=ytdlp SIXEL=libsixel
}

package() {
  cd "${srcdir}/${pkgname}"
  make DESTDIR="${pkgdir}/" PREFIX="/usr" install
  # The VERSION file is only consumed at build time
  rm -r "${pkgdir}/usr/share/${pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
