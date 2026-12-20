# Maintainer: legit{biz} research <research at legitbiz dot xyz>
pkgname=unredact-tools
_name=unredact_tools
pkgver=0.2.3
pkgrel=1
pkgdesc="See what metadata and hidden content your files leak, then scrub them locally"
arch=('any')
url="https://unredact.tools"
license=('MIT')
depends=('python' 'python-pillow' 'python-pymupdf' 'python-pikepdf' 'python-lxml')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools' 'python-setuptools-scm')
optdepends=('python-pillow-heif: HEIC/HEIF images'
            'python-opencv: face and QR detection'
            'python-numpy: face and QR detection'
            'python-zxing-cpp: barcode detection'
            'python-geonamescache: offline place names for GPS tags'
            'ffmpeg: audio and video metadata'
            'tesseract: OCR of text in images')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('293b6010813af61978c5a37b7d598556bcda37e940b884d1e81394bc7a614c65')

build() {
  cd "$_name-$pkgver"
  SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
