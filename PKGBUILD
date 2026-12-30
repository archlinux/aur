pkgname=python-timezonefinder-data
pkgver=4.2026.6
pkgrel=1
pkgdesc="Timezone boundary data used by python-timezonefinder"
arch=(any)
url="https://pypi.org/project/timezonefinder-data/"
license=('ODbL')
depends=()
makedepends=('python-setuptools')
optdepends=()
conflicts=()
source=("https://files.pythonhosted.org/packages/d1/3a/11646d57c8f2d1651ff39cc825f2c8bf6566028f3098576ce5dc4c61ee82/timezonefinder_data-${pkgver}-py3-none-any.whl")
sha256sums=('35d6302b86e61693ff86c3aa2284da7126ec324df8c4254f6e910cf3e7e0e9e1')

package() {
  python -m installer -d "$pkgdir" "timezonefinder_data-${pkgver}-py3-none-any.whl"
}
