# Maintainer: Pawel Krawczyk <https://aur.archlinux.org/account/kravietz>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=sigstore
pkgname=python-$_name
pkgver=4.6.0
pkgrel=1
pkgdesc='A tool for signing and verifying Python package distributions.'
arch=('any')
url="https://github.com/sigstore/$_name-python"
license=('Apache-2.0')
depends=('python'
         'python-cryptography'
         'python-id'
         'python-pydantic'
         'python-pyjwt'
         'python-rich'
         'python-rfc8785'
         'python-rfc3161-client'
         'python-sigstore-models'
         'python-sigstore-rekor-types'
         'python-tuf'
         'python-urllib3'
         'python-securesystemslib'
         'python-platformdirs')
makedepends=('python-uv-build'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pretend')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7dc8a9e5ebdc922e03fbc23abcac9e63f1ded6963835e38a1529ec80f4bbe2a9')

prepare() {
  cd "$_name-python-$pkgver"
  # Use the uv_build version shipped by Arch
  sed -i '/^requires = /s/"uv_build *[<>=!~][^"]*"/"uv_build"/' pyproject.toml
}

build() {
  cd "$_name-python-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-python-$pkgver"
  python -m pytest "${pytest_options[@]}" test/unit test/integration
}

package() {
  cd "$_name-python-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
