# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=python-parllama
_pkgname=parllama
pkgver=0.10.1
pkgrel=1
pkgdesc="Terminal UI for Ollama and other LLM providers (Textual-based TUI)"
arch=('any')
url="https://github.com/paulrobello/parllama"
license=('MIT')
depends=('python' 'python-httpx' 'python-pillow' 'python-pydantic' 'python-dotenv' 'python-pytz' 'python-requests' 'python-rich' 'python-textual' 'python-orjson' 'python-pypdf' 'python-keyring')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
optdepends=(
	'python-litellm: LiteLLM provider support'
	'python-openai: OpenAI provider'
	'python-anthropic: Anthropic provider'
	'python-google-generativeai: Google/Gemini provider'
	'python-langchain-openai: LangChain OpenAI integration'
	'python-cryptography: encryption of the secrets vault'
)
_tag="v${pkgver}"
_srcdir="parllama-${pkgver}"
source=("$_pkgname-$pkgver.tar.gz::https://codeload.github.com/paulrobello/parllama/tar.gz/refs/tags/$_tag")
sha256sums=('e54804ffb8b15b877ac7906e5fdbacdfa489680928f6096f23fd6ac1f0e246a9')

build() {
	cd "$_srcdir"
	rm -rf dist
	python -m build --wheel --no-isolation
}

package() {
	cd "$_srcdir"
	python -m installer --no-compile --destdir="$pkgdir" dist/*.whl
	install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
	install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$_pkgname/CHANGELOG.md"
	install -Dm644 CONTRIBUTING.md "$pkgdir/usr/share/doc/$_pkgname/CONTRIBUTING.md"
	install -Dm644 project_design.md "$pkgdir/usr/share/doc/$_pkgname/project_design.md"
	install -Dm644 docs/reference/configuration.md "$pkgdir/usr/share/doc/$_pkgname/configuration.md"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}
