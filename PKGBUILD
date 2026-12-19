# Maintainer: Martin Rys <https://rys.rs/contact>
# Contributor: Andrew Shark <ashark linuxcomp ru>

pkgname="python-type-enforced"
_name=${pkgname#python-}
_name2="type_enforced"
pkgver=2.14.0
pkgrel=1
pkgdesc="Check if type annotations correspond the reality at runtime"
arch=("x86_64")
url="https://github.com/connor-makowski/type_enforced"
license=("MIT")
depends=(python)
makedepends=(
	nanobind
	python-build
	python-installer
	python-scikit-build-core)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/connor-makowski/type_enforced/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('7ae0fa549c17b10a576af54a07b883171d8cc0e88fd2e4c7d4606a68f55b6244')

build() {
	cd "${_name2}-${pkgver}"
	TYPE_ENFORCED_REQUIRE_CPP=1 python -m build --wheel --no-isolation
}

package() {
	cd "${_name2}-${pkgver}"
	python -m installer --destdir="${pkgdir}" dist/*.whl

	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
