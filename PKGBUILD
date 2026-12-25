# Maintainer: Kostiantyn Kushnir <chpock@gmail.com>

pkgname=repowise
pkgver=0.65.0
pkgrel=2
pkgdesc='Codebase intelligence, CLI, MCP server and web dashboard for AI coding agents'
arch=('x86_64')
url='https://github.com/repowise-dev/repowise'
license=('AGPL-3.0-or-later' 'MIT')
depends=('python' 'git' 'sqlite' 'nodejs>=20' 'glibc' 'libgcc' 'libstdc++')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'uv' 'npm')
options=('!strip' '!debug')
_grammars_url='https://files.pythonhosted.org/packages/11/98/d32c3ed2ad58cc7113a5085a79fcbe65947ac4b4d12f87bff6bb0d07d44b/repowise_grammars-0.1.0-py3-none-manylinux_2_17_x86_64.whl'
_grammars_sha256='92ce16a1d2f4bc52519ad3504739408be1683edde3b0a0f9f17dfc691d261371'
_grammars_wheel=${_grammars_url##*/}
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        'repowise-launcher'
        'numpy-override.txt'
        'collect-web-licenses.py'
        "${_grammars_url}")
noextract=("${_grammars_wheel}")
sha256sums=('5701e51b8333aab5b3b2ebaadeaf3ebd8b9b1dc2c04461430ad4d0101e0132ba'
            '1c6316c1cd1dce80446e855da07199c472cf975d2cf89b8eef8cc23a592bf01c'
            '38d150a56e1f1c4d011b91f167656e2093e872123d1dbb44ce6795bd985f2f74'
            'b8eb4bfabc15976ccac077c97a7d3be8b03edc52ff7636c8c6fd13d10d03deda'
            '92ce16a1d2f4bc52519ad3504739408be1683edde3b0a0f9f17dfc691d261371')

_needs_numpy_compat() {
  # A changed/split upstream lock must not inherit the old NumPy workaround.
  python - <<'PY'
import tomllib
with open('uv.lock', 'rb') as stream:
    lock = tomllib.load(stream)
versions = {p['version'] for p in lock['package'] if p['name'] == 'numpy'}
print('true' if versions == {'1.26.4'} else 'false')
PY
}

prepare() {
  # updpkgsums computes hashes from downloaded bytes. Keep PyPI's expected
  # digest separately so regeneration cannot accept a different wheel.
  printf '%s  %s\n' "${_grammars_sha256}" "${srcdir}/${_grammars_wheel}" | sha256sum --check --strict
}

build() {
  cd "${pkgname}-${pkgver}"
  export UV_PYTHON_DOWNLOADS=never
  uv export --frozen --package repowise --no-default-groups --no-emit-workspace \
    --output-file "${srcdir}/runtime-requirements.txt" >/dev/null
  local overrides=()
  local needs_numpy_compat
  # Do not run the probe as an if-condition: inspection errors must stop the
  # build, not be mistaken for a valid answer that no override is needed.
  needs_numpy_compat=$(_needs_numpy_compat)
  # Only the documented old pin needs a compatibility exception. A newer upstream
  # lock must be used unchanged, so this workaround cannot silently override it.
  if [[ "$needs_numpy_compat" == true ]]; then
    overrides=(--overrides "${srcdir}/numpy-override.txt")
  fi
  uv venv --clear --relocatable --python /usr/bin/python "${srcdir}/runtime"
  uv pip install --python "${srcdir}/runtime/bin/python" --link-mode=copy \
    --require-hashes --only-binary=:all: "${overrides[@]}" \
    --requirement "${srcdir}/runtime-requirements.txt"
  python -m build --wheel --no-isolation

  export NEXT_TELEMETRY_DISABLED=1 NEXT_PUBLIC_REPOWISE_API_URL=''
  npm ci --workspace packages/web
  npm run build --workspace packages/web
}

check() {
  uv pip check --python "${srcdir}/runtime/bin/python"
  PYTHONDONTWRITEBYTECODE=1 "${srcdir}/runtime/bin/python" - <<'PY'
import numpy
from tree_sitter import Language, Parser, Query, QueryCursor
import tree_sitter_cpp

assert numpy.array([1, 2]) @ numpy.array([3, 4]) == 11
language = Language(tree_sitter_cpp.language())
tree = Parser(language).parse(b'int value() { return 1; }')
query = Query(language, '(function_definition declarator: (function_declarator declarator: (identifier) @name)) @function')
matches = QueryCursor(query).matches(tree.root_node)
assert matches and matches[0][1]['name'][0].text == b'value'
PY
}

package() {
  cd "${pkgname}-${pkgver}"
  install -d "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  cp -a "${srcdir}/runtime" "${pkgdir}/usr/lib/repowise"
  # uv uses .lock to serialize installs into the venv. It is not runtime state:
  # uv creates it on demand, so omit it from the package without touching the build venv.
  rm -f -- "${pkgdir}/usr/lib/repowise/.lock"
  # The native installer writes final interpreter paths without recording the
  # temporary wheel location as an installation source.
  python - "${pkgdir}" dist/*.whl "${srcdir}/${_grammars_wheel}" <<'PY'
import sys
import sysconfig
from installer import install
from installer.destinations import SchemeDictionaryDestination
from installer.sources import WheelFile

scheme = sysconfig.get_paths(vars={'base': '/usr/lib/repowise', 'platbase': '/usr/lib/repowise'})
destination = SchemeDictionaryDestination(
    scheme, interpreter='/usr/lib/repowise/bin/python', script_kind='posix',
    destdir=sys.argv[1], bytecode_optimization_levels=(),
)
for path in sys.argv[2:]:
    with WheelFile.open(path) as wheel:
        install(wheel, destination, additional_metadata={'INSTALLER': b'installer\n'})
PY
  install -m755 "${srcdir}/repowise-launcher" "${pkgdir}/usr/bin/repowise"
  local command
  for command in repowise-augment repowise-rewrite; do
    ln -s "../lib/repowise/bin/${command}" "${pkgdir}/usr/bin/${command}"
  done

  local web="${srcdir}/${pkgname}-${pkgver}/packages/web"
  local standalone="${web}/.next/standalone"
  local destination
  destination=$(mktemp -d "${srcdir}/web-bundle.XXXXXXXX")
  cp -a "${standalone}/packages/web/server.js" "${destination}/"
  cp -a "${standalone}/packages/web/.next" "${destination}/"
  cp -a "${web}/.next/static" "${destination}/.next/"
  cp -a "${web}/public" "${destination}/"
  cp -a "${standalone}/node_modules" "${destination}/"
  cp -a "${standalone}/packages/web/node_modules/." "${destination}/node_modules/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgdir}/usr/lib/repowise"/lib/python*/site-packages/repowise_grammars-*.dist-info/licenses/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/repowise-grammars/LICENSE"
  # Standalone tracing keeps executable dependencies but drops their notices.
  # Preserve the originals, including READMEs containing bundled-library licenses.
  python "${srcdir}/collect-web-licenses.py" "$PWD" "$destination" \
    "${pkgdir}/usr/share/licenses/${pkgname}/web"
  tar -czf "${pkgdir}/usr/lib/repowise/repowise-web.tar.gz" -C "${destination}" .
  rm -r -- "${destination}"
}
