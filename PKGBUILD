# Maintainer: lucas007 <lucaszhou007@163.com>

# AUR's python-resvg_py is 0.3.2; docvortex requires >=0.5.0.
pkgname=python-resvg-py
_name=resvg_py
pkgver=0.5.0
pkgrel=1
pkgdesc='High level Python wrapper of resvg for SVG rasterisation'
arch=('x86_64')
url='https://github.com/baseplate-admin/resvg_py'
license=('MIT')
depends=('python' 'glibc' 'gcc-libs')
provides=('python-resvg_py')
# Replace the older AUR python-resvg_py (0.3.2), which ships the same module.
replaces=('python-resvg_py')
conflicts=('python-resvg_py')
makedepends=('python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/9e/08/217f2289ceb16a4eafd9c9c6f69aa3221ef047a6abe4ff1ce5c8d6be87d8/resvg_py-0.5.0-cp310-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl")
sha512sums=('191bd1cc305978c1b08be582a8e0435190433d30ab88f003662a897181836cfc0063703d785b745159e5af0e1ca2b6343224bd171a56504ba2f32495b8faf5f8')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-cp310-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp310-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
