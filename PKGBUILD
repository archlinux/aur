# Maintainer: Gilrain <gilrain+libre.arch A_T castelmo DOT_ re>

pkgname=crowdsec-blocklist-import
pkgver=3.9.0
pkgrel=1
pkgdesc="Blocklists for CrowdSec bouncers."
arch=('any')
license=('MIT')
url="https://github.com/wolffcatskyy/${pkgname}"
depends=('python-requests<3.0.0' 'python-dotenv<2.0.0')
optdepends=('python-prometheus_client<1.0.0' 'crowdsec')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'python-prometheus_client<1.0.0')
checkdepends=('python-pytest' 'python-requests-mock')
backup=("etc/conf.d/${pkgname}")
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz"
        "${pkgname}.service"
        "${pkgname}.timer")
sha256sums=('78dd317231834fd7e22263188422db9afd6714be79e36bcf7acea73625d61a86'
            '1d4dde062ff9ebc5428a63914e5e5d8151d24696db014ceff34d7536317d5044'
            '9b7d5f48e29db7b35e292cbfa9f53b7ae2ad203037b25ffa774d6ba63a949fad')

build() {
  cd "${srcdir}"/${pkgname}-${pkgver}
  python -m build --wheel --no-isolation
}

check() {
  cd "${srcdir}"/${pkgname}-${pkgver}
  python -m pytest
}

package() {
  cd "${srcdir}"/${pkgname}-${pkgver}
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"

  install -Dm600 .env.example "${pkgdir}/etc/conf.d/${pkgname}"
  install -Dm644 "${srcdir}/${pkgname}".{service,timer} -t "${pkgdir}/usr/lib/systemd/system/"
}
