# Maintainer: Colin Keenan
#
# mdBun for Arch Linux and its relatives, built from the newest commit on GitHub.
# In this folder:  makepkg -si

pkgname=mdbun-git
pkgver=r108.980434a
pkgrel=1
pkgdesc="Read, search and write Markdown in your browser, with math: notes, and PDF textbooks converted by pdf2md"
arch=('any')
url="https://github.com/colinkeenan/mdBun"
# mdBun itself; the type it carries (CMU Serif and STIX Two Text, KaTeX's math italic);
# the README's pictures of MIT OpenCourseWare's notes.
license=('AGPL-3.0-or-later' 'OFL-1.1' 'MIT' 'CC-BY-NC-SA-4.0')
depends=('bun' 'bash' 'coreutils' 'util-linux' 'curl' 'psmisc' 'xdg-utils')
makedepends=('git')
provides=('mdbun')
conflicts=('mdbun')
source=("$pkgname::git+https://github.com/colinkeenan/mdBun.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$pkgname"
  # build.sh writes into `md` where the server and bun will be, and into the desktop file
  # where `md` will be.
  MDBUN_DIR=/usr/share/mdbun MDBUN_BUN=/usr/bin/bun MDBUN_BINDIR=/usr/bin bash build.sh
}

package() {
  cd "$pkgname"
  install -Dm755 build/md "$pkgdir/usr/bin/md"
  install -Dm644 -t "$pkgdir/usr/share/mdbun" server.ts emojis.json favicon.svg
  install -Dm644 -t "$pkgdir/usr/share/mdbun/fonts" fonts/*
  install -Dm644 build/mdBun.desktop "$pkgdir/usr/share/applications/mdBun.desktop"
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/mdBun.svg"
  # The manual can be read with mdBun itself:  md /usr/share/doc/mdbun-git/MANUAL.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md MANUAL.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/screenshots" screenshots/*
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" fonts/*.txt
}
