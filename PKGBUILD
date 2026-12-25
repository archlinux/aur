# Maintainer: Pranit Bauva <pranit@bauva.com>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=databricks-agents
pkgname=python-$_name
pkgver=1.13.0
pkgrel=1
pkgdesc='Mosaic AI Agent Framework SDK.'
arch=('any')
url="https://pypi.org/project/$_name"
license=('LicenseRef-Databricks')
depends=('python'
         'python-boto3'
         'python-botocore'
         'python-databricks-sdk'
         'python-dataclasses-json'
         'python-googleapis-common-protos'
         'python-jinja'
         'python-mlflow-skinny'
         'python-numpy'
         'python-pandas'
         'python-pydantic'
         'python-tenacity'
         'python-tiktoken'
         'python-tqdm'
         'python-urllib3')
makedepends=('python-installer')
provides=('python-databricks-agent')
conflicts=('python-databricks-agent')
replaces=('python-databricks-agent')
source=("https://files.pythonhosted.org/packages/py3/${_name::1}/$_name/${_name//-/_}-$pkgver-py3-none-any.whl")
noextract=("${_name//-/_}-$pkgver-py3-none-any.whl")
sha256sums=('36f100704085b7eae75c81f6f10f9e23f6980a5d076cc73e438c95164cb982a6')

package() {
  python -m installer --destdir="$pkgdir" *.whl
  rm "$pkgdir"/usr/lib/python*/site-packages/databricks/__init__.py
  sed -n '/^# License$/,$p' "$pkgdir"/usr/lib/python*/site-packages/${_name//-/_}-$pkgver.dist-info/METADATA | install -Dm644 /dev/stdin "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
