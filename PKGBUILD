# Maintainer: yznnyz <yzniu1@gmail.com>
# Contributor: Claudia Pellegrino <aur ät cpellegrino.de>
pkgname=python-julius
_name=julius
pkgver=0.2.8
pkgrel=1
pkgdesc='Fast PyTorch based DSP for audio and 1D signals'
arch=('any')
url='https://github.com/adefossez/julius'
license=('MIT')
depends=(
  'python'
  'python-pytorch'
)
makedepends=(
  'python-build'
  'python-hatchling'
  'python-installer'
)
checkdepends=(
  'python-pytest'
  'python-resampy'
)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name}-${pkgver}.tar.gz")
sha256sums=('d691e651200930affea4f6c849c26e95fec846087281ae3d1a7757eac90253d5')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_name}-${pkgver}"
  # PyTorch 2.16 removed TorchScript
  python -m pytest -k 'not torchscript'
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
