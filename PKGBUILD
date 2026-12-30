# Maintainer: federico.cerruti <cerruti.federico@gmail.com>

pkgname=tookie-osint
pkgver=4.3
pkgrel=1
pkgdesc='OSINT tool that finds social media accounts by username'
arch=('any')
url='https://github.com/Alfredredbird/tookie-osint'
license=('MIT')
# selenium and flask are imported at startup, even without --webscraper
depends=(
  'python'
  'python-colorama'
  'python-flask'
  'python-pysocks'
  'python-requests'
  'python-selenium'
  'python-urllib3'
)
optdepends=(
  'chromium: browser and driver for the --webscraper mode'
  'google-chrome: alternative browser for the --webscraper mode'
  'tor: route traffic through Tor with --tor'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b14f131a3e25a993845745c612e971cc372fa9167cc26615140d450d49f0b302')

build() {
  cd "$pkgname-$pkgver"

  # Upstream's install.sh creates a virtualenv in /opt; use system Python instead
  cat > "$pkgname.sh" <<END
#!/bin/sh
exec /usr/bin/python /usr/share/$pkgname/brib.py "\$@"
END
}

check() {
  cd "$pkgname-$pkgver"
  PYTHONDONTWRITEBYTECODE=1 python -m unittest tests.test_webscraper_classify
}

package() {
  cd "$pkgname-$pkgver"
  local appdir="/usr/share/$pkgname"

  install -Dm755 "$pkgname.sh" "$pkgdir/usr/bin/$pkgname"

  # The program looks for config/ and sites/ next to its own modules, and the
  # package name "modules" is too generic for site-packages
  install -Dm644 brib.py -t "$pkgdir$appdir/"
  install -Dm644 modules/*.py -t "$pkgdir$appdir/modules/"
  install -Dm644 config/* -t "$pkgdir$appdir/config/"
  install -Dm644 sites/* -t "$pkgdir$appdir/sites/"
  python -m compileall -q -s "$pkgdir" "$pkgdir$appdir"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
