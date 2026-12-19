# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pyvkfft
pkgver=2025.1.1
pkgrel=1
pkgdesc='Python bindings for CUDA and OpenCL FFTs using VkFFT'
arch=(x86_64)
url=https://github.com/vincefn/pyvkfft
license=(MIT)
depends=(python python-numpy python-psutil python-pyopencl cuda nvidia-utils ocl-icd libgcc libstdc++ glibc)
makedepends=(python-build python-installer python-setuptools python-wheel vkfft=1.3.4 gcc opencl-headers)
checkdepends=(python-scipy python-pycuda)
optdepends=('python-pycuda: CUDA arrays' 'python-cupy: CUDA arrays' 'python-scipy: reference FFTs and accuracy tests' 'python-pyfftw: extended-precision reference FFTs' 'python-matplotlib: benchmark plots' 'python-py-cpuinfo: benchmark system details' 'python-scikit-cuda-git: cuFFT benchmark comparisons' )
source=(python-pyvkfft-2025.1.1.tar.gz::https://github.com/vincefn/pyvkfft/archive/refs/tags/2025.1.1.tar.gz system-vkfft.patch)
sha256sums=(ca8b0db053f7eba1e4705d362348c7cf84659e8c69f4a5783c3c3053c1782335 fd42b0f16cab09230a991af78ca0df7e029738406ad741231a40444ec58555d3)

prepare() {
  cd "pyvkfft-$pkgver"
  patch -Np1 -i "$srcdir/system-vkfft.patch"
}
build() {
  cd "pyvkfft-$pkgver"
  export CUDA_PATH=/opt/cuda CC=gcc CXX=g++
  export VKFFT_BACKEND=cuda,opencl
  python -m build --wheel --no-isolation
  # Upstream catches CUDA discovery errors; do not ship a silent fallback.
  python - <<'PYCHECK'
import glob,zipfile
with zipfile.ZipFile(glob.glob('dist/*.whl')[0]) as wheel:
    names=wheel.namelist()
    assert any('/_vkfft_cuda.' in n and n.endswith('.so') for n in names)
    assert any('/_vkfft_opencl.' in n and n.endswith('.so') for n in names)
PYCHECK
}
check() {
  cd "pyvkfft-$pkgver"
  # The upstream FFT suite initializes GPU contexts during collection. Keep it
  # for GPU-enabled makepkg runs; the separate GPU proof runs this same suite
  # against the installed artifact after the ordinary CPU build.
  if [[ -e /dev/nvidiactl ]]; then
    python -m installer --destdir="$srcdir/check-root" dist/*.whl
    local site_packages=$(python -c 'import site; print(site.getsitepackages()[0])')
    PYTHONPATH="$srcdir/check-root$site_packages" python -m pyvkfft.scripts.pyvkfft_test --quick --backend pycuda
  else
    printf '%s\n' 'GPU upstream FFT suite requires a CUDA device; scheduled as separate installed-artifact validation.'
  fi
}
package() {
  cd "pyvkfft-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
