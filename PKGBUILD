# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=strands-agents
pkgname=python-$_name
pkgver=1.71.0
pkgrel=1
pkgdesc='A model-driven approach to building AI agents in just a few lines of code.'
arch=('any')
_repo='https://github.com/strands-agents/harness-sdk'
url="$_repo/tree/main/strands-py"
license=('Apache-2.0')
depends=('python'
         'python-boto3'
         'python-botocore'
         'python-docstring-parser'
         'python-httpx'
         'python-jsonschema'
         'python-mcp'
         'python-pydantic'
         'python-typing_extensions'
         'python-yaml'
         'python-watchdog'
         'python-opentelemetry-api'
         'python-opentelemetry-sdk'
         'python-opentelemetry-instrumentation-threading')
makedepends=('python-hatchling'
             'python-hatch-vcs'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-pytest-timeout'
              'python-pytest-xdist'
              'python-moto'
              'python-anthropic'
              'python-google-genai'
              'python-litellm'
              'python-openai'
              'python-llama-api-client'
              'python-mistralai'
              'python-ollama'
              'python-markdownify'
              'python-beautifulsoup4'
              'python-pydantic-monty'
              'python-aws-bedrock-token-generator'
              'python-writer-sdk'
              'python-mypy-boto3-sagemaker-runtime'
              'python-opentelemetry-exporter-otlp-proto-http'
              'python-opentelemetry-processor-baggage'
              'python-a2a-sdk'
              'python-sse-starlette'
              'uvicorn'
              'python-fastapi'
              'python-starlette'
              'python-cedarpy'
              'python-genai-prices'
              'python-dogwood-aws'
              'python-aws-sdk-bedrock-runtime'
              'python-awscrt'
              'python-smithy-aws-core'
              'python-smithy-core'
              'python-smithy-http'
              'python-prompt_toolkit'
              'python-rich'
              'python-websockets'
              'python-pywebrtc-audio'
              'python-numpy')
optdepends=('python-sqlalchemy: a2a'
            'python-greenlet: a2a'
            'python-asyncpg: a2a'
            'python-aiomysql: a2a'
            'python-aiosqlite: a2a'

            'python-cedar-policy-mcp-schema-generator: cedar'

            'python-pyaudio: bidi-pyaudio'

            'python-sqlalchemy: bidi-all'
            'python-greenlet: bidi-all'
            'python-asyncpg: bidi-all'
            'python-aiomysql: bidi-all'
            'python-aiosqlite: bidi-all'

            'python-sqlalchemy: all'
            'python-greenlet: all'
            'python-asyncpg: all'
            'python-aiomysql: all'
            'python-aiosqlite: all'
            'python-cedar-policy-mcp-schema-generator: all')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/python/v$pkgver.tar.gz"
        'aws-sdk-bedrock-runtime-aio.patch'
        'a2a-sdk-1.x.patch')
sha256sums=('9ac194db0db010059fd0f18a9bedbe9a5b0187cce7c91f6b1d3ee6609d53a311'
            'b4177603d5b215dbd819c41652452784a6e57810c1865e20754f094ff3120a90'
            '5270c8de4ed194a6a39f4318204ef03348cf31d41c510c2b7523b074fa510054')

prepare() {
  cd "harness-sdk-python-v$pkgver/strands-py"
  # aws-sdk-bedrock-runtime 0.15 moved the async client to its aio package and renamed the async smithy classes
  patch -Np1 -i "$srcdir"/aws-sdk-bedrock-runtime-aio.patch
  # a2a-sdk 1.x replaced the pydantic types with protobuf messages and the server apps with route factories
  patch -Np1 -i "$srcdir"/a2a-sdk-1.x.patch
}

build() {
  cd "harness-sdk-python-v$pkgver/strands-py"
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    -n auto
  )
  cd "harness-sdk-python-v$pkgver/strands-py"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "harness-sdk-python-v$pkgver/strands-py"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
