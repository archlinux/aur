# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=pywebrtc-audio
pkgname=python-$_name
pkgver=0.2.0
pkgrel=1
pkgdesc='Python bindings for the WebRTC audio processing module.'
arch=('x86_64' 'aarch64')
url="https://github.com/strands-labs/$_name"
license=('Apache-2.0')
depends=('python'
         'python-numpy'
         'glibc'
         'libgcc'
         'libstdc++')
makedepends=('python-scikit-build-core'
             'pybind11'
             'python-build'
             'python-installer'
             'abseil-cpp')
checkdepends=('python-pytest')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('be04c2815fed409c3cf64ae70ca267208c3067a155794dd2c09e6e114899ec1f')

prepare() {
  cd "$_name-$pkgver"
  # Use the scikit-build-core version shipped by Arch
  sed -i '/^requires = /s/"scikit-build-core[<>=!~][^"]*"/"scikit-build-core"/' pyproject.toml
  # Use the pybind11 version shipped by Arch
  sed -i '/^requires = /s/"pybind11[<>=!~][^"]*"/"pybind11"/' pyproject.toml
  # Use the system abseil headers instead of the bundled copy
  rm -r vendor/webrtc_audio/abseil
  sed -i '/abseil/d' vendor/webrtc_audio/CMakeLists.txt
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
