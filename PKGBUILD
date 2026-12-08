# Maintainer: Aseem Athale <athaleaseem@gmail.com>
# Contributor: kpcyrd <git@rxv.cc>

_pyname="mt940"
pkgname="python-mt-940"
pkgver="5.1.3"
pkgrel=4
pkgdesc="A library to parse MT940 files and returns smart Python collections for statistics and manipulation"
arch=(any)
url="https://github.com/WoLpH/mt940"
license=('BSD')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-uv-build')
source=("https://github.com/WoLpH/mt940/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha512sums=('07bd31d628ccf220bff4a1ac6d25819ac9552020378529ea30f55f11c4b75c897f210c68f4bac1a435c511e76c7e25d75b158c66d8dfbb613917b7402283d76c')
b2sums=('0e5532fa09248a583d9b63a8c2870e9a1ede1a82fb55569b92b40d0f4bfa94e3801352db17d65514b0cbcf05ea7585c1d3cb46c6b679b16fa91a8a227835928e')

build() {
  cd "${_pyname}-${pkgver}"
	python -m build --wheel --no-isolation
}

package() {
  cd "${_pyname}-${pkgver}"
	python -m installer --destdir "$pkgdir" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
