# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=ha-mcp
_name=ha_mcp
pkgver=10.0.0
pkgrel=1
pkgdesc="Configure and automate Home Assistant with Claude, ChatGPT, and other AI assistants"
arch=('any')
url="https://github.com/homeassistant-ai/ha-mcp"
license=('MIT')
# pydantic-monty is deliberately not a dependency. Upstream pins it to ==0.0.18
# for the opt-in beta tool ha_manage_custom_tool, which calls the one-shot
# Monty(code, ...) API; Arch's python-pydantic-monty 1.7.0 replaced that with a
# worker pool and split the runtime into its own package, and upstream closed
# the upgrade request keeping the pin (homeassistant-ai/ha-mcp#3360). Without
# the module ha-mcp skips registering that tool and logs a warning; with 1.7.0
# installed it registers and fails on call.
depends=(
  'python'
  'python-aiofile'
  'python-anyio'
  'python-authlib'
  'python-certifi'
  'python-cyclopts'
  'python-cryptography'
  'python-dotenv'
  'python-email-validator'
  'python-exceptiongroup'
  'python-griffelib'
  'python-httpx'
  'python-httpx2'
  'python-joserfc'
  'python-jsonref'
  'python-jsonschema'
  'python-jsonschema-path'
  'python-keyring'
  'python-openapi-pydantic'
  'python-opentelemetry-api'
  'python-packaging'
  'python-platformdirs'
  'python-psutil'
  'python-py-key-value-aio'
  'python-pydantic'
  'python-pydantic-settings'
  'python-pyjwt'
  'python-pyperclip'
  'python-python-multipart'
  'python-rich'
  'python-socksio'
  'python-sse-starlette'
  'python-starlette'
  'python-truststore'
  'python-typing_extensions'
  'python-typing-inspection'
  'python-tzdata'
  'python-ulid-transform'
  'python-uncalled-for'
  'python-watchfiles'
  'python-yaml'
  'uvicorn'
)
makedepends=('python-build' 'python-installer' 'python-uv-build')
source=("${pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${_name}-${pkgver}.tar.gz")
sha256sums=('5826126bc2002a1d16a1d466cb34795baf34db21e63fd073727a8f032555f8ce')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${pkgname}/json" |
    python3 -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

prepare() {
  cd "${srcdir}/${_name}-${pkgver}"
  # Arch's python-uv-build is 0.14; the sdist's build-system pins the backend
  # to an exact older release.
  sed -i 's/"uv_build[^"]*"/"uv_build"/' pyproject.toml
  python3 -c 'import tomllib; r = tomllib.load(open("pyproject.toml", "rb"))["build-system"]["requires"]; assert r == ["uv_build"], r' || return 1
}

build() {
  cd "${srcdir}/${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${srcdir}/${_name}-${pkgver}"
  local checkroot="${srcdir}/check-root"
  local purelib
  purelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  rm -rf "${checkroot}"
  mkdir -p "${checkroot}/home" "${checkroot}/config" "${checkroot}/cache" \
    "${checkroot}/state" "${checkroot}/data"
  python -m installer --destdir="${checkroot}" dist/*.whl || exit 1

  HOME="${checkroot}/home" XDG_CONFIG_HOME="${checkroot}/config" \
    XDG_CACHE_HOME="${checkroot}/cache" XDG_STATE_HOME="${checkroot}/state" \
    XDG_DATA_HOME="${checkroot}/data" PYTHONNOUSERSITE=1 \
    PYTHONPATH="${checkroot}${purelib}" \
    "${checkroot}/usr/bin/ha-mcp-smoke-test" || exit 1

  [[ "$(PYTHONNOUSERSITE=1 PYTHONPATH="${checkroot}${purelib}" \
    "${checkroot}/usr/bin/ha-mcp" --version)" == "${pkgname} ${pkgver}" ]] || exit 1
}

package() {
  cd "${srcdir}/${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
