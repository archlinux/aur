# Maintainer: Rohit Goswami (HaoZeke) <rohit.goswami@aol.com>

pkgname=python-eon-schema
_name=eon_schema
pkgver=0.2.4
pkgrel=1
pkgdesc="Shared eOn Cap'n Proto SSoT, job-config pydantic models, and API specs"
arch=('any')
url='https://github.com/TheochemUI/eOn'
license=('BSD-3-Clause')
depends=('python' 'python-pydantic>=2' 'python-typing_extensions>=4')
makedepends=(
  'python-build'
  'python-hatchling'
  'python-installer'
  'python-wheel'
)
options=('!debug')
source=("https://files.pythonhosted.org/packages/45/e1/6d2273fa32b70714a3e14b3a4d1d397e94a288e2efb823a8dd61b7b92740/${_name}-${pkgver}.tar.gz")
sha256sums=('70aedbf3fc514315a845c795d925f64f4767ac75602885a5394e40f167e48fee')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
