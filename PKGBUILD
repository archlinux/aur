# Maintainer: lucas007 <lucaszhou007@163.com>
pkgname=python-lm-format-enforcer
_name=lm_format_enforcer
pkgver=0.11.3
pkgrel=2
pkgdesc='Enforce the output format (JSON schema, regex, etc.) of a language model'
arch=('x86_64')
url='https://pypi.org/project/lm-format-enforcer/'
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-poetry-core' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/84/d5/41cd417ba7dfdbbcfe46cebf81fb3dfd7c591b89897560ad05bb410a465d/lm_format_enforcer-0.11.3.tar.gz")
sha512sums=('7a5f20310caf5e3ee5bc613c5a0fbaea3e157baf123c00a2a725a9635f5374d550206d1e22665e09aa686d89d88cdd827d0a24553bc61fcc4f69a42b3c6b5143')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
