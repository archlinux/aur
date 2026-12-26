# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=dspy
pkgname=python-$_name
pkgver=3.5.1
pkgrel=2
pkgdesc='The framework for programming (not prompting) language models'
arch=('any')
url="https://github.com/stanfordnlp/$_name"
license=('MIT')
depends=('python'
         'python-regex'
         'python-tqdm'
         'python-requests'
         'python-certifi'
         'python-pydantic'
         'python-pyyaml'
         'python-jsonschema'
         'python-diskcache'
         'python-json_repair'
         'python-anyio'
         'python-cachetools'
         'python-cloudpickle'
         'python-gepa')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-mock'
              'python-pytest-asyncio'
              'python-pytest-codspeed'
              'python-pillow'
              'python-datamodel-code-generator'
              'python-numpy'
              'python-openai'
              'python-mcp'
              'python-datasets'
              'python-pandas'
              'python-optuna'
              'python-langchain-core'
              'deno'
              'python-litellm'
              'python-tenacity'
              'git')
optdepends=('python-openai: openai'

            'python-weaviate-client: weaviate'

            'python-mcp: mcp'

            'deno: deno'

            'python-langchain-core: langchain'

            'python-optuna: optuna'

            'python-numpy: numpy'

            'python-litellm: litellm'
            'python-tenacity: litellm')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
        'litellm-extra-headers.patch')
sha256sums=('75d6f24e7caa5dc66d56ca99fccabf09405b1ba2ea8d5e6554f20a33f825484e'
            '15a36665184a1216655aa64aff36fc2ff37231dbc1a5b4d4b217ce1cbbda0432')

prepare() {
  cd "$_name-$pkgver"
  # Use the setuptools version shipped by Arch
  sed -i '/^requires = /s/"setuptools[<>=!~][^"]*"/"setuptools"/' pyproject.toml
  # Set the version from the release tag, as upstream's release workflow does
  sed -i "/#replace_package_version_marker/{n;s/=\"[^\"]*\"/=\"$pkgver\"/;}" pyproject.toml dspy/__metadata__.py
  # Merge extra_headers into headers, since litellm can ignore extra_headers when headers is also set
  patch -Np1 -i "$srcdir"/litellm-extra-headers.patch
  # Keep the case-insensitive headers object in the test server, since clients can send header names in lowercase
  sed -i 's/"headers": dict(self\.headers)/"headers": self.headers/' tests/clients/test_registered_providers.py
  # Newer python-mcp 2 versions leave out the titles generated from field names in tool schemas
  sed -i 's/{"title": "[^"]*", "type"/{"type"/' tests/utils/test_mcp.py
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --extra
    --deno
  )
  cd "$_name-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
