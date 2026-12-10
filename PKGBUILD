# Maintainer: Mohamed Jouini <amad3v at gmail dot com>

pkgname=qtrename
_name=QtRename
pkgver=2.0.0
pkgrel=1
pkgdesc="Feature-rich bulk renamer for files and folders (Qt 6)"
arch=('any')
url="https://github.com/amad3v/QtRename"
license=('MIT')
depends=('hicolor-icon-theme' 'python' 'pyside6')
makedepends=('python-build' 'python-installer' 'python-uv-build')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5a90b3d82098e1ad6573b02e97bb1c282f1b70c8f47990177c52049fd77bf7b3')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  rm -rf test-install
  python -m installer --destdir=test-install dist/*.whl
  local site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  QT_QPA_PLATFORM=offscreen PYTHONPATH="$PWD/test-install$site_packages" python -m pytest -q
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 packaging/linux/qtrename.desktop "$pkgdir/usr/share/applications/qtrename.desktop"
  install -Dm644 packaging/linux/qtrename.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/qtrename.svg"
}
