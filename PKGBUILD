# Maintainer: Stefanie Jane <stef@hyperbliss.tech>

pkgname=sibyl
pkgver=1.7.1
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
    "sibyl-dev-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/33/a3/ef5f6ddbcb29abacd8edb00eb7ab85524fe71eae4fa1f3a198bf9c6a8dbe/sibyl_dev-1.7.1.tar.gz"
    "sibyl-core-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/4f/ef/b5a6a5d111d9eb75ea61cf5a7d56c41d091a0be606f9dd404d6247e13a5c/sibyl_core-1.7.1.tar.gz"
)
sha256sums=(
    '3c11122084a853ea32b8c5f722e454884fa4e18634508a2a0d1461ca82513ba9'
    '2b07bbc7b9e4dadb78cc355de3be2126fe932f1b8846a773835233ad7b4f4190'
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
