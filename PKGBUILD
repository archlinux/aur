# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=azure-ai-voicelive
pkgname=python-$_name
pkgver=1.3.2
pkgrel=1
pkgdesc='Microsoft Azure AI Voice Live Client Library for Python'
arch=('any')
_repo='https://github.com/Azure/azure-sdk-for-python'
url="$_repo/tree/main/sdk/voicelive/$_name"
license=('MIT')
depends=('python'
         'python-isodate'
         'python-azure-core'
         'python-typing_extensions')
makedepends=('python-setuptools'
             'python-build'
             'python-installer'
             'python-wheel')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-pytest-rerunfailures'
              'python-aiohttp'
              'python-dotenv'
              'python-certifi'
              'python-urllib3'
              'python-configargparse'
              'glibc'
              'libgcc'
              'libstdc++'
              'zlib'
              'icu'
              'openssl-3'
              'git')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/${_name}_$pkgver.tar.gz")
_proxyver=1.0.0-dev.20260521.2
source_x86_64=("test-proxy-$_proxyver-x86_64.tar.gz::https://github.com/Azure/azure-sdk-tools/releases/download/Azure.Sdk.Tools.TestProxy_$_proxyver/test-proxy-standalone-linux-x64.tar.gz")
source_aarch64=("test-proxy-$_proxyver-aarch64.tar.gz::https://github.com/Azure/azure-sdk-tools/releases/download/Azure.Sdk.Tools.TestProxy_$_proxyver/test-proxy-standalone-linux-arm64.tar.gz")
noextract=("test-proxy-$_proxyver-x86_64.tar.gz"
           "test-proxy-$_proxyver-aarch64.tar.gz")
sha256sums=('bf5c1efd1f0785fb951d82b168abe6a513df5aeff2a46602f391ae5c7452b5c0')
sha256sums_x86_64=('ea0aa71e50fc279e511ba245d3457a9e9c8b5cce60bd58080b3e6ff48bb4cbcd')
sha256sums_aarch64=('edaf248684072b7d84c426ea5b6d20a3df96aa649280fc31452c1c2bb7effb3b')

prepare() {
  cd "azure-sdk-for-python-${_name}_$pkgver/sdk/voicelive/$_name"
  # Use the setuptools version shipped by Arch
  sed -i '/^requires = /s/"\([^"<>=!~]*\)[<>=!~][^"]*"/"\1"/g' pyproject.toml ../../../eng/tools/azure-sdk-tools/pyproject.toml
  # devtools_testutils finds the repository root through its .git folder
  mkdir ../../../.git
  # Use the test proxy from the sources instead of downloading it during the tests
  mkdir ../../../.proxy
  bsdtar -xf "$srcdir"/test-proxy-$_proxyver-$CARCH.tar.gz -C ../../../.proxy
  echo "$_proxyver" > ../../../.proxy/downloaded_version.txt
  # Don't restore the test assets with git during the tests: the tests that use them are live only
  rm assets.json
}

build() {
  cd "azure-sdk-for-python-${_name}_$pkgver/sdk/voicelive/$_name"
  python -m build --wheel --no-isolation
  python -m build --wheel --no-isolation ../../../eng/tools/azure-sdk-tools
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "azure-sdk-for-python-${_name}_$pkgver/sdk/voicelive/$_name"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -m installer ../../../eng/tools/azure-sdk-tools/dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "azure-sdk-for-python-${_name}_$pkgver/sdk/voicelive/$_name"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
