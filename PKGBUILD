# Maintainer: Anton Makrushin <makrusan at gmail dot com>

pkgname=agterm-linux-bin
pkgver=0.48.0
pkgrel=2
pkgdesc='Simply good terminal with a full control API (GTK/libadwaita Linux fork of agterm)'
arch=(x86_64)
url='https://github.com/melonamin/agterm-linux'
license=(MIT)
depends=(bash glibc gtk4 libadwaita libepoxy webkitgtk-6.0 python jq curl librsvg webp-pixbuf-loader)
makedepends=(patchelf)
optdepends=('zsh: live session restore with zsh'
            'fish: live session restore with fish'
            'revdiff: review diffs and files with inline annotations in an overlay')
provides=(agterm-linux)
conflicts=(agterm-linux)
options=(!strip !debug)
source=("$url/releases/download/linux-v$pkgver/agterm-linux-v$pkgver-x86_64.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/melonamin/agterm-linux/linux-v$pkgver/LICENSE")
sha256sums=('f4c7c07722104097f31a09ac5cce09e7b57f69b5ff564d2a55e086bfe24211af'
            '155d97114b2d9b7f66181d0ba258aca57f97b8b957dd1662745bf57218c41ef3')

package() {
  install -d "$pkgdir/usr/lib" "$pkgdir/usr/bin" "$pkgdir/usr/share/icons"
  cp -a agterm-linux "$pkgdir/usr/lib/"
  patchelf --set-rpath '$ORIGIN/../lib' "$pkgdir/usr/lib/agterm-linux/bin/agterm-linux.bin"
  ln -s /usr/lib/agterm-linux/bin/agterm-linux "$pkgdir/usr/bin/agterm-linux"
  ln -s /usr/lib/agterm-linux/bin/agtermctl "$pkgdir/usr/bin/agtermctl"

  local share="$pkgdir/usr/lib/agterm-linux/share"
  install -Dm644 "$share/applications/io.github.melonamin.agterm.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "$share/pixmaps/io.github.melonamin.agterm.png" -t "$pkgdir/usr/share/pixmaps/"
  cp -a "$share/icons/hicolor" "$pkgdir/usr/share/icons/"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
