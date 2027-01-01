pkgname=python-radexreader
pkgver=1.4.0
pkgrel=1
pkgdesc='Reader for the RADEX RD1212 and ONE Geiger counters'
url='https://github.com/luigifab/python-radexreader'
license=('GPL2' 'MIT')
arch=('any')
depends=('python-pyusb' 'python-pyserial' 'hicolor-icon-theme')
makedepends=('librsvg' 'desktop-file-utils' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://github.com/luigifab/python-radexreader/archive/v${pkgver}/python-radexreader-${pkgver}.tar.gz")
sha256sums=('0dc8b43dd7a80e34939474a7b3e7686197bb6e85d9a573d5413ef390b7876af7')

prepare() {
  cd "$pkgname-$pkgver"
  sed -i 's/radexreader-local /python3-radexreader-zst /g' src/radexreader-cli.py
  sed -i 's/\#\!\/usr\/bin\/python3/\#/g' src/radexreader/__init__.py
}

build() {
  cd "$pkgname-$pkgver/src"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver/src"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dpm 755 radexreader-cli.py "$pkgdir/usr/bin/radexreader"
  cd ..

  install -dm 755 "$pkgdir/usr/share/applications/"
  desktop-file-install --dir="$pkgdir/usr/share/applications/" "data/radexreader.desktop"
  install -Dpm 644 data/fr.luigifab.radexreader.metainfo.xml "$pkgdir/usr/share/metainfo/fr.luigifab.radexreader.metainfo.xml"
  install -Dpm 644 data/radexreader.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/radexreader.svg"
  for size in 16 22 24 32 48 64 128; do
    install -dm 755 "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    rsvg-convert -w $size -h $size data/radexreader.svg -o "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/radexreader.png"
  done

  install -Dpm 644 data/radexreader.bash "$pkgdir/usr/share/bash-completion/completions/radexreader"
  install -Dpm 644 data/radexreader.1 "$pkgdir/usr/share/man/man1/radexreader.1"
  install -Dpm 644 data/radexreader.fr.1 "$pkgdir/usr/share/man/fr/man1/radexreader.1"

  install -Dpm 644 scripts/debian/python3-radexreader.udev "$pkgdir/usr/lib/udev/rules.d/60-$pkgname.rules"

  install -Dpm 644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  #install -Dpm 644 LICENSE  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}