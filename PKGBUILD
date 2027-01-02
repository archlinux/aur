# Maintainer: agony <27015 at riseup dot net>

pkgname=python-zensical-ui
_name=zensical_ui
pkgver=0.0.48
pkgrel=1
pkgdesc='Templates and browser assets for Zensical'
arch=('any')
url='https://github.com/zensical/ui'
license=('MIT')
depends=('python')
makedepends=('python-build' 'python-hatchling' 'python-installer')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name}-${pkgver}.tar.gz")
sha256sums=('d007f21806cbd2d0e4170a1c22034f7ef0091534d58efd74497fb8440879ceee')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation --outdir "${srcdir}/wheel"
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" "${srcdir}"/wheel/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
