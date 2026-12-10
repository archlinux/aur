# Maintainer: Mohamed Jouini <amad3v at gmail dot com>

pkgname=qtrename-git
_name=qtrename
pkgver=2.0.0.r1.g79c1beb
pkgrel=1
pkgdesc="Feature-rich bulk renamer for files and folders (Qt 6), development version"
arch=('any')
url="https://github.com/amad3v/QtRename"
license=('MIT')
depends=('hicolor-icon-theme' 'python' 'pyside6')
makedepends=('git' 'python-build' 'python-installer' 'python-uv-build')
checkdepends=('python-pytest')
provides=("$_name")
conflicts=("$_name")
source=("$_name::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_name"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$_name"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name"
  rm -rf test-install
  python -m installer --destdir=test-install dist/*.whl
  local site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  QT_QPA_PLATFORM=offscreen PYTHONPATH="$PWD/test-install$site_packages" python -m pytest -q
}

package() {
  cd "$_name"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 packaging/linux/qtrename.desktop "$pkgdir/usr/share/applications/qtrename.desktop"
  install -Dm644 packaging/linux/qtrename.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/qtrename.svg"
}
