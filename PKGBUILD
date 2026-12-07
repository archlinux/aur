# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=exosphere
pkgver=3.0.5
pkgrel=1
pkgdesc="Patch reporting for remote Unix systems with a CLI and TUI"
arch=('any')
url="https://github.com/mrdaemon/exosphere"
license=('MIT')
depends=('fabric' 'python' 'python-cyclopts' 'python-filelock' 'python-invoke' 'python-jinja' 'python-packaging' 'python-paramiko' 'python-platformdirs' 'python-prompt_toolkit' 'python-pydantic' 'python-rich' 'python-textual' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-uv-build')
source=("https://files.pythonhosted.org/packages/source/e/exosphere_cli/exosphere_cli-${pkgver}.tar.gz")
sha256sums=('fdb752dc103c0ff3387105e30c6f5607ed5bdf8208a2da61d9db0add85a6ec9b')

build() {
  cd "exosphere_cli-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "exosphere_cli-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
