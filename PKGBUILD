pkgname=graphify-bin
pkgver=0.9.133
pkgrel=2
pkgdesc="AI coding assistant skill - turn any folder into a queryable knowledge graph"
arch=(x86_64 aarch64)
url="https://graphify.net"
license=(MIT)
makedepends=("python-build" "python-installer" "python-wheel" "python-setuptools")
depends=("python>=3.10" "python" "python-pip")
conflicts=("graphifyy")
provides=(graphify)

source=("https://files.pythonhosted.org/packages/source/g/graphifyy/graphifyy-${pkgver}.tar.gz")
sha256sums=('b6d7c3091bcf2a591ab8e66f58972a17c538db0171af3a62124ab1cd5fbe9fdd')

build() {
    cd "${srcdir}/graphifyy-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/graphifyy-${pkgver}"
    python -m installer --destdir="${pkgdir}" --prefix=/usr dist/*.whl
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/graphify-bin/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/graphify-bin/README.md"
}