# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aye-chat
pkgver=0.58.0
pkgrel=1
pkgdesc="AI-powered terminal workspace"
arch=('any')
url="https://github.com/acrotron/aye-chat"
license=('MIT')
depends=('python' 'python-chromadb' 'python-httpx' 'python-keyring' 'python-pathspec' 'python-pillow' 'python-prompt_toolkit' 'python-pygments' 'python-rapidfuzz' 'python-rich' 'python-typer')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools' 'python-setuptools-scm')
source=("https://files.pythonhosted.org/packages/source/a/ayechat/ayechat-${pkgver}.tar.gz")
sha256sums=('ab92868b73e47b96b7403b7d8925b7c290beb626f9a0a678aad2c365650c35b9')

build() {
  cd "ayechat-${pkgver}"
  export SETUPTOOLS_SCM_PRETEND_VERSION="${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "ayechat-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
