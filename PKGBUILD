# Maintainer: envolution
# Contributor: Ankit Bhatia <ankbhatia19@gmail.com>
# shellcheck shell=bash disable=SC2034,SC2154

pkgname=('python-ultralytics')
_pkgname='ultralytics'
pkgver=8.4.230
_pkgdir=${_pkgname}-${pkgver}
pkgrel=2
pkgdesc="Object detection, multi-object tracking, instance segmentation, pose estimation and image classification."
url="https://github.com/ultralytics/ultralytics"
depends=(
  'python'
  'python-numpy>=1.23'
  'python-polars>=0.20'
  'python-nvidia-ml-py>=12'
  'python-ultralytics-platform>=0.1.102'
  'python-matplotlib'
  'python-opencv'
  'python-pillow'
  'python-requests'
  'python-scipy'
  'python-pytorch'
  'python-torchvision'
  'python-tqdm'
  'python-psutil'
  'python-py-cpuinfo'
  'python-ultralytics-thop>=2.2.4'
  'python-pandas'
  'python-seaborn'
  'python-lap>=0.5.12'
  'python-sentry_sdk'
  'python-flatbuffers'
  'yt-dlp'
  'python-onnx')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=(ipython)
optdepends=('ipython: notebook output for environment checks'
            'python-tensorflow: TensorFlow model export and inference')
license=('AGPL-3.0-or-later')
arch=('any')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ultralytics/ultralytics/archive/refs/tags/v${pkgver}.tar.gz"
        "ultralytics-rocm-nms.patch")
sha256sums=('c2e5c4feda17619162f3fd12a60b228e177703bdb7a48f05ecc0cb30c76318d2'
            'e104e307a3e84a299d732614f9b7170fd0dd296cf554eeb2917d37ace25d41f0')

prepare() {
  cd "${_pkgdir}"
  patch -Np1 -i "${srcdir}/ultralytics-rocm-nms.patch"
}

build() {
  cd "${_pkgdir}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_pkgdir}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  # Keep upstream test files out of the installed Python module directory.
  local _site_packages=$(python -c "import sysconfig; print(sysconfig.get_paths()['purelib'])")
  rm -rf "${pkgdir}${_site_packages}/tests"
}
# vim:set ts=2 sw=2 et:
