# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=sigstore-rekor-types
pkgname=python-$_name
pkgver=0.0.18
pkgrel=1
pkgdesc="Python models for Rekor's API types."
arch=('any')
url="https://github.com/trailofbits/$_name"
license=('Apache-2.0')
depends=('python'
         'python-pydantic'
         'python-email-validator')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c117a518c76325583838218176a881c2b78faddda8592e0b3c6a20578eb74ce2')

prepare() {
  cd "$_name-$pkgver"
  # Use the setuptools version shipped by Arch
  sed -i '/^requires = /s/"setuptools *[<>=!~][^"]*"/"setuptools"/' pyproject.toml
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
