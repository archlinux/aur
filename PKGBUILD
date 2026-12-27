# Maintainer: yznnyz <yzniu1@gmail.com>
# Contributor: Claudia Pellegrino <aur ät cpellegrino.de>
pkgname=python-diffq
_name=diffq
pkgver=0.2.4
pkgrel=3
pkgdesc='Differentiable quantization using pseudo quantization noise'
arch=('x86_64')
url='https://github.com/facebookresearch/diffq'
license=('CC-BY-NC-4.0')
depends=(
  'glibc'
  'python'
  'python-numpy'
  'python-pytorch'
)
makedepends=(
  'cython'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=(
  'python-torchvision'
)
optdepends=(
  'python-einops: to run the included cifar example'
  'python-hydra-colorlog: to run the included cifar example'
  'python-hydra-core: to run the included cifar example'
  'python-submitit: to run the included cifar example'
  'python-timm: to run the included cifar example'
  'python-torchvision: to run the included cifar example'
)
source=("${_name}-${pkgver}.tar.gz::https://github.com/facebookresearch/diffq/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bf93786e7af523d0a72bad4a111831095e1908a2ddf1f829fb371cd86b644ede')

prepare() {
  cd "${_name}-${pkgver}"

  # The tests run against the built package, outside the source tree
  mkdir tmp_test
  mv diffq/tests tmp_test/tests
  sed -i 's/diffq\.\(tests\)/\1/' tmp_test/tests/*.py

  # PyTorch 2.16 removed TorchScript, which diffq.ts_export writes
  sed -i -e 's/^import torch$/import unittest\n&/' \
    -e 's/^    def test_torchscript_export/    @unittest.skipUnless(hasattr(torch.jit, "script"), "no TorchScript")\n&/' \
    tmp_test/tests/test_diffq.py

  # bitpack.pack() takes an integer
  sed -i 's/\(pack_fn(.*, \)\(self\.bits\)/\1int(\2)/' diffq/uniform.py
}

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir=tmp_install dist/*.whl
  local site_packages
  site_packages=$(python -c 'import site; print(site.getsitepackages()[0])')
  env -C tmp_test PYTHONPATH="${PWD}/tmp_install${site_packages}" \
    python -m unittest discover
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -d "${pkgdir}/usr/share/${pkgname}"
  cp -R --preserve=mode examples -t "${pkgdir}/usr/share/${pkgname}"
  # The other examples are git submodules, which the archive leaves empty
  find "${pkgdir}/usr/share/${pkgname}" -type d -empty -delete
}
