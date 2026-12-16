# Maintainer: Bruce Zhang <BruceZhang1993@users.noreply.github.com>
pkgname=open-inphic-driver
pkgver=0.6.2
pkgrel=1
pkgdesc='Unofficial settings and firmware upgrade tool for INPHIC mice'
arch=('any')
url='https://github.com/BruceZhang1993/open-inphic-driver'
license=('MIT')
depends=('python' 'python-pyqt6' 'qt6-declarative' 'systemd')
makedepends=('python-build' 'python-installer' 'python-setuptools')
checkdepends=('python-pytest')
optdepends=('bluez: Bluetooth battery status'
            'innoextract: extract firmware from the vendor installer')
source=("open-inphic-driver-v0.6.2.tar.gz::https://github.com/BruceZhang1993/open-inphic-driver/archive/refs/tags/v0.6.2.tar.gz"
        'open-inphic.desktop')

export PYTHONNOUSERSITE=1

prepare() {
  cd "$pkgname-$pkgver"
  sed -i "s/^version = .*/version = \"$pkgver\"/" pyproject.toml
}

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  QT_QPA_PLATFORM=offscreen python -m pytest -q
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -d "$pkgdir/usr/lib/udev/rules.d"
  mv "$pkgdir/usr/share/open-inphic/udev/70-inphic-x9-pro.rules" \
    "$pkgdir/usr/lib/udev/rules.d/"
  rmdir "$pkgdir/usr/share/open-inphic/udev" "$pkgdir/usr/share/open-inphic"
  install -Dm644 "$srcdir/open-inphic.desktop" "$pkgdir/usr/share/applications/open-inphic.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('c0560b1d0dcc69af8f313cf4a3fc9709bf86a8dd7413b607560f7961090f5eb7'
            '0a1cbc51be31b38e97897017af81af1a35edeff3a1973d8b8502d3d3dc1ae5a0')
