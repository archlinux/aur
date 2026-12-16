# Maintainer: Bruce Zhang <BruceZhang1993@users.noreply.github.com>
pkgname=open-inphic-driver
pkgver=0.5.1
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
source=("open-inphic-driver-v0.5.1.tar.gz::https://github.com/BruceZhang1993/open-inphic-driver/archive/refs/tags/v0.5.1.tar.gz"
        'open-inphic.desktop')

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
sha256sums=('ea24e91d0cc7905c5c3bd2e8216e1a655c3a39d4ab5c690964431aa56ba257df'
            '022438a9257bfd2c70e4f9b1bf0d8212d0408d1dc4c3028ce9e67dd45d0db2bd')
