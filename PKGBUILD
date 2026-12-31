# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=strands-agents
pkgname=python-$_name
pkgver=1.72.0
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
optdepends=('python-anthropic: anthropic'

            'python-google-genai: gemini'

            'python-litellm: litellm'
            'python-openai: litellm'

            'python-llama-api-client: llamaapi'

            'python-mistralai: mistral'

            'python-ollama: ollama'

            'python-markdownify: web-fetch'
            'python-beautifulsoup4: web-fetch'

            'python-pydantic-monty: programmatic-tool-caller'

            'python-openai: openai'
            'python-aws-bedrock-token-generator: openai'

            'python-writer-sdk: writer'

            'python-mypy-boto3-sagemaker-runtime: sagemaker'
            'python-openai: sagemaker'

            'python-opentelemetry-exporter-otlp-proto-http: otel'
            'python-opentelemetry-processor-baggage: otel'

            'python-a2a-sdk: a2a'
            'python-sse-starlette: a2a'
            'python-sqlalchemy: a2a'
            'python-greenlet: a2a'
            'python-asyncpg: a2a'
            'python-aiomysql: a2a'
            'python-aiosqlite: a2a'
            'uvicorn: a2a'
            'python-httpx: a2a'
            'python-fastapi: a2a'
            'python-starlette: a2a'

            'python-cedarpy: cedar'
            'python-cedar-policy-mcp-schema-generator: cedar'

            'python-genai-prices: cost-estimator'

            'python-dogwood-aws: dogwood'

            'python-aws-sdk-bedrock-runtime: bidi'
            'python-awscrt: bidi'
            'python-smithy-aws-core: bidi'
            'python-smithy-core: bidi'
            'python-smithy-http: bidi'

            'python-prompt_toolkit: bidi-io'
            'python-rich: bidi-io'

            'python-google-genai: bidi-google'

            'python-openai: bidi-openai'
            'python-websockets: bidi-openai'

            'python-pywebrtc-audio: bidi-aec'
            'python-numpy: bidi-aec'

            'python-pyaudio: bidi-pyaudio'

            'python-a2a-sdk: bidi-all'
            'python-sse-starlette: bidi-all'
            'python-sqlalchemy: bidi-all'
            'python-greenlet: bidi-all'
            'python-asyncpg: bidi-all'
            'python-aiomysql: bidi-all'
            'python-aiosqlite: bidi-all'
            'uvicorn: bidi-all'
            'python-httpx: bidi-all'
            'python-fastapi: bidi-all'
            'python-starlette: bidi-all'
            'python-aws-sdk-bedrock-runtime: bidi-all'
            'python-awscrt: bidi-all'
            'python-smithy-aws-core: bidi-all'
            'python-smithy-core: bidi-all'
            'python-smithy-http: bidi-all'
            'python-pywebrtc-audio: bidi-all'
            'python-numpy: bidi-all'
            'python-google-genai: bidi-all'
            'python-prompt_toolkit: bidi-all'
            'python-rich: bidi-all'
            'python-opentelemetry-exporter-otlp-proto-http: bidi-all'
            'python-opentelemetry-processor-baggage: bidi-all'

            'python-a2a-sdk: all'
            'python-sse-starlette: all'
            'python-sqlalchemy: all'
            'python-greenlet: all'
            'python-asyncpg: all'
            'python-aiomysql: all'
            'python-aiosqlite: all'
            'uvicorn: all'
            'python-httpx: all'
            'python-fastapi: all'
            'python-starlette: all'
            'python-anthropic: all'
            'python-aws-sdk-bedrock-runtime: all'
            'python-awscrt: all'
            'python-smithy-aws-core: all'
            'python-smithy-core: all'
            'python-smithy-http: all'
            'python-pywebrtc-audio: all'
            'python-numpy: all'
            'python-google-genai: all'
            'python-prompt_toolkit: all'
            'python-rich: all'
            'python-opentelemetry-exporter-otlp-proto-http: all'
            'python-opentelemetry-processor-baggage: all'
            'python-cedarpy: all'
            'python-cedar-policy-mcp-schema-generator: all'
            'python-genai-prices: all'
            'python-dogwood-aws: all'
            'python-litellm: all'
            'python-openai: all'
            'python-llama-api-client: all'
            'python-mistralai: all'
            'python-ollama: all'
            'python-aws-bedrock-token-generator: all'
            'python-pydantic-monty: all'
            'python-writer-sdk: all'
            'python-mypy-boto3-sagemaker-runtime: all'
            'python-markdownify: all'
            'python-beautifulsoup4: all')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/python/v$pkgver.tar.gz"
        'aws-sdk-bedrock-runtime-aio.patch'
        'a2a-sdk-1.x.patch')
sha256sums=('b1c591939db82f7acfc506dbac92cf1f698090a825c1b2d4669df3721d52a226'
            '49dd9ecac0cbfa03aa812424055297a5f3c01d8377cf788559a30c1a62cd15e7'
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
