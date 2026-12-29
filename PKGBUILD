# Maintainer: BloodshedRomance
pkgname=whopinged
_tag=0.3.0
pkgver=$_tag
pkgrel=1
pkgdesc="See which server and channel that Discord ping came from: a searchable Discord notification history"
arch=(any)
url="https://github.com/BloodshedRomance/whopinged"
license=(GPL-3.0-or-later)
depends=(hicolor-icon-theme libpulse pyside6 python systemd)
install=$pkgname.install
source=("$pkgname-$_tag.tar.gz::$url/archive/refs/tags/v$_tag.tar.gz"
        "$pkgname.desktop")
sha256sums=('7a0a092420bb739e387522ce594dccc12865222a44c557bf6827cfb1d14f2e63'
            '66aa8c0c5a1ce2fc9d671637881dcb79e994c17a71e6937cc4acc40ce2e97176')

check() {
  cd "$pkgname-$_tag"
  python -m unittest discover -s tests
}

package() {
  cd "$pkgname-$_tag"
  local site=$(python -c 'import site; print(site.getsitepackages()[0])')
  install -d "$pkgdir$site"
  cp -r whopinged "$pkgdir$site/"
  find "$pkgdir" -name __pycache__ -prune -exec rm -r {} +
  python -m compileall -q -s "$pkgdir" "$pkgdir$site/whopinged"
  printf '#!/bin/sh\nexec /usr/bin/python -I -m whopinged "$@"\n' > whopinged.sh
  install -Dm755 whopinged.sh "$pkgdir/usr/bin/whopinged"
  install -Dm644 "$srcdir/whopinged.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 whopinged/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/whopinged.svg"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
