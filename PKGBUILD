# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=aws-sdk-bedrock-runtime
pkgname=python-$_name
pkgver=0.15.0
pkgrel=1
pkgdesc='Python client for Amazon Bedrock Runtime.'
arch=('any')
_repo='https://github.com/awslabs/aws-sdk-python'
url="$_repo/tree/develop/clients/$_name"
license=('Apache-2.0')
depends=('python'
         'python-smithy-aws-core'
         'python-smithy-aws-event-stream'
         'python-smithy-json'
         'python-smithy-core'
         'python-smithy-http'
         'python-aiohttp'
         'python-yarl'
         'python-urllib3')
makedepends=('python-hatchling'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-smithy-test'
              'python-awscrt')
optdepends=('python-awscrt: awscrt')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/$_name/v$pkgver.tar.gz")
sha256sums=('83eafe9efb4959362050613e3952e0705e061934c56afc01da975a83c0f57d9d')

build() {
  cd "aws-sdk-python-$_name-v$pkgver/clients/$_name"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "aws-sdk-python-$_name-v$pkgver/clients/$_name"
  PYTHONPATH="$PWD/src" python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "aws-sdk-python-$_name-v$pkgver/clients/$_name"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
