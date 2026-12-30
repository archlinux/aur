# Maintainer: Stefanie Jane <stef@hyperbliss.tech>

pkgname=sibyl
pkgver=1.11.0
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
    "sibyl-dev-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/32/cc/91587c6ee1e20c49c9a0d67ba18113f462d793140e3ab38cbf017cdf3e9e/sibyl_dev-1.11.0.tar.gz"
    "sibyl-core-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/5b/05/8bcbd6c4d7535868690c4e74a7cadc01ae5c7d190648bd9ed99bd1caafb8/sibyl_core-1.11.0.tar.gz"
)
sha256sums=(
    '4465f56d76fc3380143ac52ccb209c8db49ffb6a7cde96b2572dc8f32649240a'
    'f33f408c58bed49830cac49ab0b0c39dd6456e2b5337fa2474019a6965a138b9'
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
