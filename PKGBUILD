# Maintainer: Antônio Breno <coisasaletaorias@gmail.com>

pkgname=munquet
pkgver=0.2.3
pkgrel=1
pkgdesc='Convert data files into efficient Parquet format'
arch=('any')
url='https://gitlab.com/zulfian1732/munquet'
license=('GPL-3.0-or-later')
depends=(
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'python'
  'python-gobject'
  'python-pyarrow'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
source=("$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('4f6e4535bcbf6c94d478b2c314db59c33dfbd80a15b93c6364f2916f3b61d271')

build() {
  cd "$pkgname-v$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-v$pkgver"
  desktop-file-validate data/io.gitlab.zulfian1732.munquet.desktop
  appstreamcli validate --no-net data/io.gitlab.zulfian1732.munquet.metainfo.xml
}

package() {
  cd "$pkgname-v$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
