# Maintainer: Stefanie Jane <stef@hyperbliss.tech>

pkgname=sibyl
pkgver=1.8.0
pkgrel=1
pkgdesc="Cross-agent memory, tasks and messages for a whole team"
arch=('any')
url="https://github.com/hyperb1iss/sibyl"
license=('Apache-2.0')
provides=('sibyl-cli')
conflicts=('sibyl-cli')
depends=(
    'docker'
    'docker-compose'
    'python>=3.13'
    'python-cryptography'
    'python-httpx'
    'python-packaging'
    'python-pydantic'
    'python-pydantic-settings'
    'python-pyjwt'
    'python-rich'
    'python-snowballstemmer'
    'python-structlog'
    'python-tomli-w'
    'python-typer'
    'python-websockets'
    'python-yaml'
)
makedepends=(
    'python-build'
    'python-hatchling'
    'python-installer'
    'python-wheel'
)
source=(
    "sibyl-dev-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/02/dc/9810a9345e549e9bdc9768630570abed94b8460661734163790be79d7754/sibyl_dev-1.8.0.tar.gz"
    "sibyl-core-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/f0/1d/8e7cc554a25aa173c538624fa255509a037ed6082e6abdfad118a0fd29d4/sibyl_core-1.8.0.tar.gz"
)
sha256sums=(
    'f2c288e755d56b9e8af480096b6fe3dba881053f8aaeae54f919e0f8684bf657'
    '0681d36eb958acbb886da5d745e0774f5e051569932eb99a8e4a0e555f8e5c14'
)

build() {
    python -m build --wheel --no-isolation "sibyl_core-${pkgver}"
    python -m build --wheel --no-isolation "sibyl_dev-${pkgver}"
}

package() {
    python -m installer --destdir="${pkgdir}" "sibyl_core-${pkgver}"/dist/*.whl
    python -m installer --destdir="${pkgdir}" "sibyl_dev-${pkgver}"/dist/*.whl
    install -Dm644 "sibyl_dev-${pkgver}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
