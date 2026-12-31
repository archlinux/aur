# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-metafile-render
_name=metafile_render
pkgver=1.0.0
pkgrel=1
pkgdesc='Render WMF and EMF files to SVG, PNG, JPEG and WebP'
arch=('x86_64')
url='https://github.com/opendatalab/metafile-render'
license=('MIT')
depends=('python' 'python-pillow' 'python-pyclipper')
makedepends=('python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/9b/65/bede2a3e22c36e27a7b25be8b92837e2f53af94fa247028a221101d24991/metafile_render-1.0.0-cp311-abi3-manylinux_2_28_x86_64.whl")
sha512sums=('170a5f38245e52d16cf923d053717e5a5376aee425cbf9f350743cdef66b40f465ac54ea67f60f748d9ba0012b410df8a74477bb9300f83cd0677357094e187b')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
