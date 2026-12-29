# Maintainer: Stefanie Jane <stef@hyperbliss.tech>

pkgname=sibyl
pkgver=1.10.0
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
    'python-anyio'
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
    "sibyl-dev-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/92/89/ced8c4cb218f05e76447ac9e667886fa3ca11964531e7e9173c98b056ea5/sibyl_dev-1.10.0.tar.gz"
    "sibyl-core-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/6e/86/ae02bbfb0c7697af2f197d4af8909dd21ab26f8a73545a30ecc7b20d7555/sibyl_core-1.10.0.tar.gz"
)
sha256sums=(
    '601217327ca33348b53206522156c744e93747f18b19fc5c8ad066bd91ef3799'
    '3182dcda495cc9bb61076574c2a060fcda2c9f75e65a4e54fd91f3751993ed23'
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
