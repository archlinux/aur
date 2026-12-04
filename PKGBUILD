# Maintainer: lucas007 <lucaszhou007@163.com>

# -bin variant: installs the prebuilt PyPI wheel of json_repair. The plain
# python-json-repair name on AUR is an unbuildable orphan (cd path bug,
# adoption request pending since 2026-12-04), so this package owns the
# '-bin' name and provides the real one for dependents (mineru stack).
# If the orphan ever gets fixed, retire or merge this alias.
pkgname=python-json-repair-bin
_name=json_repair
pkgver=0.64.10
pkgrel=1
pkgdesc='Repair broken JSON strings (prebuilt PyPI wheel)'
arch=('any')
url='https://github.com/mangiucugna/json_repair'
license=('MIT')
depends=('python')
provides=('python-json-repair=0.64.10')
conflicts=('python-json-repair')
makedepends=('python-installer')
source=("${_name}-${pkgver}-py3-none-any.whl::https://files.pythonhosted.org/packages/6e/11/8cc9e39ff1c5766904ae793a054690831bab32ca314bc0da6fd325e92893/json_repair-0.64.10-py3-none-any.whl")
sha512sums=('48d31a44404b071350a9c1893b00d205195b6a450d4d4657fda602a60e94b9f1504148c0edf71c144f80d2ffa43b60189b4e322f2d660a789ba4c6f8f73275d7')

package() {
  cd "$srcdir"
  python -m installer --destdir="$pkgdir" "${_name}-${pkgver}-py3-none-any.whl"
}
