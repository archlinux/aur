# Maintainer: Stefanie Jane <stef@hyperbliss.tech>

pkgname=sibyl
pkgver=1.9.0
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
    "sibyl-dev-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/76/69/74623eb993cbe05687de83db591e94c44db72d3e509556ca051edb18a0c7/sibyl_dev-1.9.0.tar.gz"
    "sibyl-core-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/4e/ed/9aa6576b6c63ee4b3b0023441a61e27203da8fafc9f72f78eca8aaaf8f3c/sibyl_core-1.9.0.tar.gz"
)
sha256sums=(
    '875ce89971527ddaf56a36c058639e4567f9001b191ec030f59ee808f4a52f33'
    'c2a80698e2397ef0bf40b2d2f96a84963990a78783823b5604734aa1f3fa9cf7'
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
