# Based on the official Arch recipe maintained by Carl Smedstad <carsme@archlinux.org>

pkgbase=python-httpx2-git
pkgname=(
  python-httpx2-git
  python-httpcore2-git
)
pkgver=2.18.1.r4.gf38bf91
pkgrel=1
pkgdesc="A next generation HTTP client for Python"
arch=(any)
url="https://github.com/pydantic/httpx2"
license=(BSD-3-Clause)
makedepends=(
  git
  python-anyio
  python-h11
  python-idna
  python-truststore
  python-build
  python-hatch-fancy-pypi-readme
  python-hatchling
  python-installer
  python-uv-dynamic-versioning
)
checkdepends=(
  python-brotli
  python-brotlicffi
  python-chardet
  python-click
  python-cryptography
  python-h2
  python-pygments
  python-pytest
  python-pytest-codspeed
  python-pytest-httpbin
  python-pytest-trio
  python-rich
  python-socksio
  python-starlette
  python-trio
  python-trustme
  python-websockets
  python-werkzeug
  python-wsproto
  uvicorn
)
source=("httpx2::git+$url#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd httpx2
  git describe --long --tags --match 'v[0-9]*' --abbrev=7 |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}

build() {
  cd httpx2
  python -m build --wheel --no-isolation --outdir dist src/httpcore2
  python -m build --wheel --no-isolation --outdir dist src/httpx2
}

check() {
  local pytest_args=(
    -m "not network and not benchmark"
    # These autodetect/charset tests assert the exact result returned by
    # chardet's heuristics, which varies between chardet releases.
    --deselect tests/httpx2/client/test_client.py::test_client_decode_text_using_autodetect
    --deselect tests/httpx2/client/test_client.py::test_client_decode_text_using_explicit_encoding
    --deselect tests/httpx2/models/test_responses.py::test_response_decode_text_using_autodetect
    --deselect tests/httpx2/models/test_responses.py::test_response_no_charset_with_cp_1252_content
    --deselect tests/httpx2/test_decoders.py::test_text_decoder_with_autodetect
    # DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. 
    -W ignore::DeprecationWarning
  )

  cd httpx2
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  # The proxy tests construct their own environment. Keep the build host's
  # proxy and bypass variables out of that subprocess.
  env -u http_proxy -u https_proxy -u all_proxy -u no_proxy \
    -u HTTP_PROXY -u HTTPS_PROXY -u ALL_PROXY -u NO_PROXY \
    test-env/bin/python -m pytest "${pytest_args[@]}"
}

package_python-httpx2-git() {
  provides=("python-httpx2=$pkgver")
  conflicts=(python-httpx2)
  depends=(
    python
    python-anyio
    "python-httpcore2-git=$pkgver"
    python-idna
    python-truststore
  )
  optdepends=(
    'python-brotli: for brotli response decompression'
    'python-brotlicffi: for brotli response decompression'
    'python-click: command line client support'
    'python-h2: HTTP/2 support'
    'python-pygments: command line client support'
    'python-rich: command line client support'
    'python-socksio: SOCKS proxy support'
    'python-trio: alternative async library'
    'python-wsproto: WebSocket support'
  )

  cd httpx2
  python -m installer --destdir="$pkgdir" dist/httpx2-*.whl
  install -vDm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE.md
}

package_python-httpcore2-git() {
  provides=("python-httpcore2=$pkgver")
  conflicts=(python-httpcore2)
  pkgdesc="A minimal low-level HTTP client for Python"
  depends=(
    python
    python-h11
    python-truststore
  )
  optdepends=(
    'python-anyio: asyncio support'
    'python-h2: HTTP/2 support'
    'python-socksio: SOCKS proxy support'
    'python-trio: trio async support'
  )

  cd httpx2
  python -m installer --destdir="$pkgdir" dist/httpcore2-*.whl
  install -vDm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE.md
}
