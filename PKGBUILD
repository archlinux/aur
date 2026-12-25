# Maintainer: graysky <therealgraysky AT proton DOT me>

pkgname=myfitnesspal-mcp
pkgver=0.7.0
pkgrel=1
pkgdesc="MCP server for MyFitnessPal: log, search, and analyze your food diary from any MCP client"
arch=(any)
url="https://github.com/Mason-Levyy/myfitnesspal-mcp"
license=(MIT)
depends=(python-curl_cffi python-lxml python-mcp python-platformdirs)
makedepends=(python-build python-hatchling python-installer)
checkdepends=(python-pytest)
optdepends=('python-playwright: auto-refresh expired session cookies via headless browser (run: playwright install chromium)')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9665a0c2099c5a3c2aab6fa4ab7bab57bb96a7513b40a8e1405ca9c7d9bf34a7')

prepare() {
    cd "${pkgname}-${pkgver}"
    sed -i 's/"curl-cffi>=0.15,<0.16"/"curl-cffi>=0.15"/' pyproject.toml
    grep -q '"curl-cffi>=0.15"' pyproject.toml
}

build() {
    cd "${pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}

check() {
    cd "${pkgname}-${pkgver}"
    local _site_packages
    _site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
    python -m installer --destdir="${srcdir}/test_dir" dist/*.whl
    PYTHONPATH="${srcdir}/test_dir${_site_packages}" pytest
}

package() {
    cd "${pkgname}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
