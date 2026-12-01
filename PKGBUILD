# Maintainer: Mateusz Gozdek <mgozdekof@gmail.com>

pkgname=python-garminconnect
_name=garminconnect
pkgver=0.3.21
pkgrel=1
pkgdesc="Python 3 API wrapper for Garmin Connect"
url="https://github.com/cyberjunky/python-garminconnect"
license=('MIT')
arch=('any')
depends=('python' 'python-garth')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-poetry-core')
optdepends=('python-curl_cffi: Cloudflare bypass')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name}-${pkgver}.tar.gz")
sha256sums=('376582e43f1ba0acdcd4d5215c466b8dafbab2eb8467e2bbfcdfeab6cbe908a1')

build() {
    cd "${_name}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_name}-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl

    # Install license if available
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
