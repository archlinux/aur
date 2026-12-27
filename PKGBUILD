# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: ThePirate42 <aur at thepirate42 dot org>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=datamodel-code-generator
pkgver=0.117.0
pkgrel=1
pkgdesc='Generate Python models from JSON Schema, OpenAPI, JSON, and YAML'
arch=('any')
url="https://github.com/$pkgname/$pkgname"
license=('MIT')
depends=('python'
         'python-argcomplete'
         'python-black'
         'python-genson'
         'python-inflect'
         'python-isort'
         'python-jinja'
         'python-pydantic'
         'python-pyyaml'
         'python-typing_extensions')
makedepends=('python-hatch-vcs'
             'python-hatchling'
             'python-build'
             'python-installer'
             'git')
checkdepends=('python-cryptography'
              'python-email-validator'
              'python-hypothesis'
              'python-hypothesis-jsonschema'
              'python-inline-snapshot'
              'python-jsonschema'
              'python-fqdn'
              'python-idna'
              'python-isoduration'
              'python-jsonpointer'
              'python-rfc3339-validator'
              'python-rfc3986-validator'
              'python-uri-template'
              'python-webcolors'
              'python-lxml'
              'python-msgspec'
              'python-pytest'
              'python-pytest-cov'
              'python-pytest-mock'
              'python-pytest-timeout'
              'python-pytest-xdist'
              'python-ulid'
              'python-time-machine'
              'python-trustme'
              'python-watchfiles'
              'python-coverage'
              'python-diff-cover'
              'python-graphql-core'
              'python-certifi'
              'python-httpx'
              'python-grpcio-tools'
              'python-ruff'
              'python-openapi-spec-validator'
              'python-prance'
              'jq'
              'nodejs'
              'uv')
optdepends=('python-pysnooper: debug'

            'python-graphql-core: graphql'

            'python-certifi: http'
            'python-httpx: http'

            'python-httpx2: httpx2'

            'python-grpcio-tools: protobuf'

            'ruff: ruff'

            'python-ryaml: ryaml'

            'python-certifi: validation'
            'python-openapi-spec-validator: validation'
            'python-prance: validation'

            'python-watchfiles: watch')
provides=("python-$pkgname=$pkgver")
conflicts=("python-$pkgname")
source=("$pkgname::git+$url.git#tag=$pkgver")
sha256sums=('fe89e29bd3748a7e76e98134a411ee9d7a4f486e85fe41b537db1295bb491ec3')

prepare() {
  cd "$pkgname"
  # Remove stale build artifacts
  git clean -dfx
  # Use the hatch-vcs version shipped by Arch
  sed -i '/^requires = \[/,/\]/s/"hatch-vcs[<>=!~][^"]*"/"hatch-vcs"/' pyproject.toml
  # Use the hatchling version shipped by Arch
  sed -i '/^requires = \[/,/\]/s/"hatchling[<>=!~][^"]*"/"hatchling"/' pyproject.toml
  # python-covdefaults isn't needed to run the tests without coverage reports
  sed -i '/^  "covdefaults",$/d' pyproject.toml
  # python-black 26.12 enables a more compact bracket style in preview mode, which the expected outputs don't use
  sed -i '$a import black; black.mode.UNSTABLE_FEATURES.add(black.mode.Preview.hug_parens_with_braces_and_square_brackets)' tests/conftest.py
  # python-grpcio-tools 1.85 words the NullValue comment differently than the version upstream tests with
  sed -i 's/a Value with a `null_value` set\\nas a JSON `null` regardless of the integer value, and so will round trip to\\na `0` value/a `Value` with a `null_value`\\nset as a JSON `null` regardless of the integer value, and so will round trip\\nto a `0` value/' "tests/data/expected/main/protobuf/main_protobuf/referenced_standard_definition_order[nullvalue].txt"
}

build() {
  cd "$pkgname"
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    -n auto
    --dist=worksteal
    -m "not perf"
  )
  cd "$pkgname"
  export DATAMODEL_CODE_GENERATOR_TEST_DEFAULT_FORMATTER=builtin
  export HOME="$srcdir"/test-home
  mkdir -p "$HOME"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "$pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
