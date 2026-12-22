# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=python-zev
_pkgname=zev
pkgver=0.12.1
pkgrel=1
pkgdesc="Look up shell commands using natural language (LLM-powered)"
arch=('any')
url="https://github.com/dtnewman/zev"
license=('MIT')
depends=('python>=3.10' 'python-questionary' 'python-rich')
optdepends=('python-azure-identity: Azure OpenAI authentication' 'xclip: portapapeles en X11' 'xsel: portapapeles en X11 (alternativa)' 'wl-clipboard: portapapeles en Wayland')
makedepends=('python-build' 'python-installer' 'python-wheel')
_tag="v${pkgver}"
_srcdir="zev-${pkgver}"
source=("$_pkgname-$pkgver.tar.gz::https://codeload.github.com/dtnewman/zev/tar.gz/refs/tags/$_tag")
sha256sums=('1ee28d8a31cb5bb77db2e4738c6d55d8c453636baa5a0c1c4947022cf8a1587c')

build() {
	cd "$_srcdir"
	python -m build --wheel --no-isolation
}

package() {
	cd "$_srcdir"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
	install -Dm644 CONTRIBUTING.md "$pkgdir/usr/share/doc/$_pkgname/CONTRIBUTING.md"
	install -Dm644 CLAUDE.md "$pkgdir/usr/share/doc/$_pkgname/CLAUDE.md"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}
