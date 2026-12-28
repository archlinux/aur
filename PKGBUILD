# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=python-par-ai-core
_pkgname=par_ai_core
pkgver=0.5.14
pkgrel=1
pkgdesc="LangChain-based tools and wrappers for multi-provider LLM applications"
arch=('any')
url="https://github.com/paulrobello/par_ai_core"
license=('MIT')
depends=(
	'python' 'python-beautifulsoup4' 'python-dotenv' 'python-html2text'
	'python-langchain' 'python-langchain-core' 'python-langchain-text-splitters'
	'python-langgraph' 'python-nest-asyncio' 'python-orjson' 'python-pydantic'
	'python-pydantic-core' 'python-requests' 'python-rich' 'python-tiktoken'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
optdepends=(
	'python-openai: OpenAI, Azure, OpenRouter and GitHub providers'
	'python-langchain-openai: OpenAI, Azure, OpenRouter and GitHub providers'
	'python-langchain-anthropic: Anthropic provider'
	'python-langchain-google-genai: Google Gemini provider'
	'python-langchain-google-community: Google integrations'
	'python-google-api-python-client: Google integrations and search'
	'python-langchain-aws: AWS Bedrock provider'
	'python-boto3: AWS Bedrock provider'
	'python-botocore: AWS Bedrock provider'
	'python-langchain-groq: Groq provider'
	'python-langchain-xai: xAI provider'
	'python-langchain-mistralai: Mistral provider'
	'python-langchain-deepseek: DeepSeek provider'
	'python-langchain-ollama: Ollama provider'
	'python-langchain-litellm: LiteLLM provider'
	'python-litellm: model pricing lookup'
	'python-langchain-community: web search'
	'python-tavily: Tavily search'
	'python-praw: Reddit search'
	'python-youtube-transcript-api: YouTube transcripts'
	'python-playwright: web scraping'
	'python-selenium: web scraping'
	'python-webdriver-manager: web scraping'
)
source=("$_pkgname-$pkgver.tar.gz::https://codeload.github.com/paulrobello/par_ai_core/tar.gz/refs/tags/v$pkgver")
sha256sums=('fe7de521384b98f414f25a840eafef68aca59934a3e80bda1f8c80a649f4f979')

build() {
	cd "$_pkgname-$pkgver"
	rm -rf dist
	python -m build --wheel --no-isolation
}

package() {
	cd "$_pkgname-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
