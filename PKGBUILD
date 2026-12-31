# Maintainer: TheFeelTrain <the@feeltra.in>

_plugin=frameprops-extended
pkgname=vsview-${_plugin}
pkgver=0.4.0
pkgrel=1
pkgdesc="A vsview plugin adding more categories and formatters to the built-in vsview frameprops tool"
arch=("x86_64")
url='https://github.com/Jaded-Encoding-Thaumaturgy/vs-view'
license=("MIT")
depends=(
    "vsview"
)
makedepends=(
	"git"
	"python-build"
	"python-installer"
	"python-wheel"
	"python-setuptools"
	"python-hatchling"
    "python-versioningit"
    "python-hatch-sbom"
)
source=("${pkgname}::git+${url}.git#tag=${_plugin}/v${pkgver}")
sha256sums=('2ea0bc97c09a778699924b531c67855b587498e424a4d19121ad2d40dbc02a53')

package() {
	cd "${pkgname}/src/plugins/${_plugin}" || exit
	python -m build --wheel --no-isolation
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
