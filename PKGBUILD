# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=speechmatics-agent-stt
pkgname=python-$_name
pkgver=0.4.0
pkgrel=1
pkgdesc='Speechmatics Agent STT Python client for agent transcription.'
arch=('any')
_repo='https://github.com/speechmatics/speechmatics-python-sdk'
url="$_repo/tree/main/sdk/agent_stt"
license=('MIT')
depends=('python'
         'python-speechmatics-rt')
makedepends=('python-setuptools'
             'python-build'
             'python-installer'
             'python-wheel')
checkdepends=('python-pytest'
              'python-pytest-asyncio')
optdepends=('python-aiohttp: jwt')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/${_name//speechmatics-/}/v$pkgver.tar.gz")
sha256sums=('576d1fab71fa37ca4c69281124390062fe16036ce31057148a29f2bf14eca9e5')

prepare() {
  cd "speechmatics-python-sdk-${_name//speechmatics-/}-v$pkgver/sdk/agent_stt"
  sed -i "s/^__version__ = \"0.0.0\"/__version__ = \"$pkgver\"/" speechmatics/agent_stt/__init__.py
}

build() {
  cd "speechmatics-python-sdk-${_name//speechmatics-/}-v$pkgver/sdk/agent_stt"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "speechmatics-python-sdk-${_name//speechmatics-/}-v$pkgver"
  PYTHONPATH="$PWD"/sdk/agent_stt pytest "${pytest_options[@]}" tests/agent_stt
}

package() {
  cd "speechmatics-python-sdk-${_name//speechmatics-/}-v$pkgver/sdk/agent_stt"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 ../../LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
