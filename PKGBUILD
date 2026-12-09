# Maintainer: aur.chaotic.cx
# Contributor: nblock <nblock [/at\] archlinux DOT us>

_pkgname="organize"
pkgname="$_pkgname"
pkgver=3.4.0
pkgrel=1
pkgdesc='A command line utility to automate file organization tasks'
url='https://github.com/tfeldmann/organize'
license=('MIT')
arch=('any')

depends=(
  'python'
  'python-arrow'
  'python-jinja'
  'python-natsort'
  'python-pdfminer'
  'python-platformdirs'
  'python-pydantic'
  'python-rich'
  'python-send2trash'
  'python-yaml'

  ## AUR
  'python-docopt-ng'
  'python-docx2txt'
  'python-exifread'
  'python-simplematch'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)

_pkgsrc="$_pkgname-$pkgver"
_pkgext="tar.gz"
source=("$_pkgsrc.$_pkgext"::"$url/archive/refs/tags/v$pkgver.$_pkgext")
sha256sums=('f76ea6360b9af0fafed4f4b7212a0eefa6418ae8e375c05b5351fa8b1219e737')

build() {
  cd "$_pkgsrc"
  python -m build --no-isolation --wheel --skip-dependency-check
}

package() {
  cd "$_pkgsrc"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
