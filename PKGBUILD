# Maintainer: Krzysztof Demir Kuźniak <krzysztofdemirkuzniak@gmail.com>

pkgname=fla2anim
pkgver=0.1.2
pkgrel=1
pkgdesc="Convert XFL-based Flash projects to Pencil2D, Synfig, AniCraft, SWF and image sequences"
arch=('any')
url="https://github.com/kuznix-code/fla2anim"
license=('MIT')

depends=(
    'python'
    'python-pillow'
)

makedepends=(
    'python-build'
    'python-installer'
    'python-setuptools'
)

checkdepends=(
    'python-pytest'
)

source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/kuznix-code/fla2anim/archive/refs/tags/v${pkgver}.tar.gz"
)

sha256sums=('1d02e6e3354c09b3d1b311fa9ec06838f11f08c9f98e7b6927cbf40832dd816c')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    python -m build --wheel --no-isolation
}

check() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    python -m pytest -q
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 LICENSE \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
