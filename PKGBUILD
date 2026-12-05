# Maintainer: lucas007 <lucaszhou007@163.com>
pkgname=python-depyf
_name=depyf
pkgver=0.20.0
pkgrel=2
pkgdesc='Decompile python functions, from bytecode to source code'
arch=('x86_64')
url='https://pypi.org/project/depyf/'
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'git')
source=("https://files.pythonhosted.org/packages/88/35/83fb0178212279aa0af031031905804c6de5618435d229f41ed21bb9ad2c/depyf-0.20.0.tar.gz")
sha512sums=('ab63ef136c517996c351b36094853a49dccd28cd72694932c2070a1761d93a343947b7d48d20d8683ed5bdf5b622f18f47d5420a7907fbeb522e1ecf66f7d110')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
