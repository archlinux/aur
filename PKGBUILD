# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=rime-api
pkgname=python-$_name
pkgver=0.6.0
pkgrel=1
pkgdesc='Generated protocol definitions for Rime text-to-speech and speech-to-text.'
arch=('any')
_repo='https://github.com/rimelabs/rime-api'
url="$_repo"
license=('Apache-2.0')
depends=('python'
         'python-protobuf'
         'python-googleapis-common-protos')
makedepends=('protobuf'
             'grpc'
             'python-hatchling'
             'python-build'
             'python-installer')
checkdepends=('python-grpcio')
optdepends=('python-grpcio: grpc')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('aea224ceda9ed8333b6251812936626be8d1e984aab94925634564c3c611667b')

prepare() {
  cd "$_name-$pkgver"
  # Assemble the Python package the way tools/build_packages.py does, without Bazel
  mkdir -p python/src/rime_api python/schema/rime
  cp schema/rime/*.proto python/schema/rime/
  cp schema/*.asyncapi.yaml python/schema/
  cp packages/README.md LICENSE NOTICE python/
  cp /usr/share/licenses/protobuf/LICENSE python/PROTOBUF_LICENSE
  sed "s/@VERSION@/$pkgver/" packages/python.toml > python/pyproject.toml
  # Use the hatchling version shipped by Arch
  sed -i '/^requires = /s/"hatchling[<>=!~][^"]*"/"hatchling"/' python/pyproject.toml
  python - "$pkgver" <<'PY'
import hashlib, json, sys
from pathlib import Path
names = ["rime/speech_to_text.proto", "rime/text_to_speech.proto",
         "speech_to_text.asyncapi.yaml", "text_to_speech.asyncapi.yaml"]
schemas = {n: hashlib.sha256((Path("schema") / n).read_bytes()).hexdigest() for n in sorted(names)}
Path("python/SOURCE.json").write_text(json.dumps({"version": sys.argv[1], "schemas": schemas}, indent=2) + "\n")
PY
}

build() {
  cd "$_name-$pkgver"
  local _googleapis=$(python -c "import google.rpc, os; print(os.path.dirname(os.path.dirname(google.rpc.__path__[0])))")
  protoc -Irime_api=schema/rime -Ischema -I"$_googleapis" \
    --python_out=python/src --pyi_out=python/src \
    --grpc_python_out=python/src --plugin=protoc-gen-grpc_python=/usr/bin/grpc_python_plugin \
    rime_api/speech_to_text.proto rime_api/text_to_speech.proto
  echo '"""Generated Rime protocol definitions."""' > python/src/rime_api/__init__.py
  touch python/src/rime_api/py.typed
  cd python
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  rm -rf test-env
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer python/dist/*.whl
  test-env/bin/python tests/packages_test.py --fixtures tests/fixtures.json
  test-env/bin/python tests/grpc_python_test.py
}

package() {
  cd "$_name-$pkgver/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
