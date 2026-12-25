# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=mypy-boto3-sagemaker-runtime
pkgname=python-$_name
pkgver=1.45.0
pkgrel=1
pkgdesc='Type annotations for the boto3 SageMakerRuntime service.'
arch=('any')
url='https://github.com/youtype/mypy_boto3_builder'
license=('MIT')
depends=('python')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name//-/_}/${_name//-/_}-$pkgver.tar.gz")
sha256sums=('a7bfc06b1cbff0db14a8640275aad73bb0013cdf79704002e67c8608532b563c')

prepare() {
  cd "${_name//-/_}-$pkgver"
  # Use the setuptools version shipped by Arch
  sed -i '/^requires = /s/"setuptools[<>=!~][^"]*"/"setuptools"/' pyproject.toml
}

build() {
  cd "${_name//-/_}-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name//-/_}-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
