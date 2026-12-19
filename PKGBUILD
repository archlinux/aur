# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-webrtc-noise-gain
pkgdesc='WebRTC audio noise suppression and automatic gain control for Python'
pkgver=1.3.0
pkgrel=1
url=https://github.com/OHF-Voice/webrtc-noise-gain
arch=(x86_64)
license=(Apache-2.0 BSD-3-Clause)
checkdepends=(python-pytest)
makedepends=(python-build python-installer python-wheel python-setuptools)
depends=(python libgcc libstdc++ glibc)
source=('python-webrtc-noise-gain-1.3.0.tar.gz::https://github.com/OHF-voice/webrtc-noise-gain/archive/refs/tags/v1.3.0.tar.gz')
sha256sums=('c4eda5e3050a62eda69843284750d744190139ae9ed2b5d8e41639048eaff195')

prepare() {
  mv webrtc-noise-gain-1.3.0 source
  cd source
  # Setuptools wheel metadata requires extension source paths relative to the project.
  sed -i 's/_DIR = Path(__file__).parent/_DIR = Path(".")/' setup.py
  # GCC 16 no longer supplies integer types through unrelated STL headers.
  sed -i '17i#include <cstdint>' webrtc-audio-processing/webrtc-audio-processing-1/api/task_queue/task_queue_base.h
  # Match build_ext's distutils namespace so its CCompiler type check succeeds.
  sed -i 's/from setuptools._distutils.unixccompiler/from distutils.unixccompiler/' setup.py
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer source/dist/*.whl
  "$srcdir/check-env/bin/python" -I -m pytest --import-mode=importlib -v \
    source/tests --junitxml="$srcdir/pytest-results.xml"
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 webrtc-audio-processing/COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm644 webrtc-audio-processing/webrtc-audio-processing-1/LICENSE "$pkgdir/usr/share/licenses/$pkgname/WebRTC-LICENSE"
  install -Dm644 webrtc-audio-processing/subprojects/abseil-cpp-20230125.1/LICENSE "$pkgdir/usr/share/licenses/$pkgname/Abseil-LICENSE"
}
