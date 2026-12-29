# Maintainer: BloodshedRomance
pkgname=whopinged
_tag=0.2.0-beta.1
pkgver=${_tag//-beta./beta}
pkgrel=1
pkgdesc="See which channel that Discord ping came from: a searchable Discord notification history"
arch=(any)
url="https://github.com/BloodshedRomance/whopinged"
license=(GPL-3.0-or-later)
depends=(hicolor-icon-theme libpulse pyside6 python systemd)
install=$pkgname.install
source=("$pkgname-$_tag.tar.gz::$url/archive/refs/tags/v$_tag.tar.gz"
        "$pkgname.desktop")
sha256sums=('c298698cd0f047350f543905f7d7e81bb2b9bc4d1f4ca02b410f8de4b5810be6'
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
