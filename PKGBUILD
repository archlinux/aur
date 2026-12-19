# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mini-swe-agent
pkgver=3.1.0
pkgrel=1
pkgdesc="Minimal AI agent that solves GitHub issues and helps in the command line"
arch=('any')
url="https://github.com/SWE-agent/mini-swe-agent"
license=('MIT')
depends=('litellm' 'python' 'python-datasets' 'python-dotenv' 'python-jinja' 'python-openai' 'python-platformdirs' 'python-prompt_toolkit' 'python-pydantic' 'python-requests' 'python-rich' 'python-tenacity' 'python-textual' 'python-typer' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/source/m/mini_swe_agent/mini_swe_agent-${pkgver}.tar.gz")
sha256sums=('819cb2141c4fa48b6333ba8d13fdafb6bd83ffe296b88901d095ee872137c924')

build() {
  cd "mini_swe_agent-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "mini_swe_agent-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
