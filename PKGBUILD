# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=aws_sdk_transcribe_streaming
pkgname=python-$_name
pkgver=0.15.0
pkgrel=1
pkgdesc='aws_sdk_transcribe_streaming client.'
arch=('any')
_repo='https://github.com/awslabs/aws-sdk-python'
url="$_repo/tree/develop/clients/${_name//_/-}"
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
checkdepends=('python-smithy-xml'
              'python-smithy-aws-checksums'
              'python-pytest'
              'python-pytest-asyncio'
              'python-smithy-test'
              'python-awscrt')
optdepends=('python-awscrt: awscrt')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/${_name//_/-}/v$pkgver.tar.gz")
sha256sums=('41309fa5e7d2e9fd4af8352b0d133a0931a712f6db399e9f0d9b8f45106f6528')

build() {
  cd "aws-sdk-python-${_name//_/-}-v$pkgver/clients/${_name//_/-}"
  python -m build --wheel --no-isolation
  python -m build --wheel --no-isolation ../aws-sdk-iam
  python -m build --wheel --no-isolation ../aws-sdk-s3
  python -m build --wheel --no-isolation ../aws-sdk-sts
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "aws-sdk-python-${_name//_/-}-v$pkgver/clients/${_name//_/-}"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -m installer ../aws-sdk-iam/dist/*.whl
  test-env/bin/python -m installer ../aws-sdk-s3/dist/*.whl
  test-env/bin/python -m installer ../aws-sdk-sts/dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "aws-sdk-python-${_name//_/-}-v$pkgver/clients/${_name//_/-}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
