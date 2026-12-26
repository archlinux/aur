# Maintainer: lucas007 <lucaszhou007@163.com>

# -bin variant: installs the prebuilt PyPI wheel of json_repair. The plain
# python-json-repair name on AUR is an unbuildable orphan (cd path bug,
# adoption request pending since 2026-12-04), so this package owns the
# '-bin' name and provides the real one for dependents (mineru stack).
# If the orphan ever gets fixed, retire or merge this alias.
pkgname=python-json-repair-bin
_name=json_repair
pkgver=0.64.11
pkgrel=1
pkgdesc='Repair broken JSON strings (prebuilt PyPI wheel)'
arch=('any')
url='https://github.com/mangiucugna/json_repair'
license=('MIT')
depends=('python')
provides=("python-json-repair=$pkgver")
conflicts=('python-json-repair')
makedepends=('python-installer')
source=("${_name}-0.64.11-py3-none-any.whl::https://files.pythonhosted.org/packages/34/5d/830e339fde8424954c79a5aaa9963b4f07096bfc5869c028967a05befd54/json_repair-0.64.11-py3-none-any.whl")
sha512sums=('58b6c857e193ba0b637a240188be833387b0b3abd6d53cece2faed8d0b472ba26bfea9a1cdd5b621ffb608712c0bc39e5a647fcf73a37acef050dcb1d9af731b')

package() {
  cd "$srcdir"
  python -m installer --destdir="$pkgdir" "${_name}-${pkgver}-py3-none-any.whl"
}
