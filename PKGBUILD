# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-metafile-render
_name=metafile_render
pkgver=0.4.2
pkgrel=1
pkgdesc='Render WMF and EMF files to SVG, PNG, JPEG and WebP'
arch=('x86_64')
url='https://github.com/opendatalab/metafile-render'
license=('MIT')
depends=('python' 'python-pillow' 'python-pyclipper')
makedepends=('python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/b5/0f/1fcbd5b7aade208ee7908f9c8a5e8ad7d501fc724ab236697457d02f28ec/metafile_render-0.4.2-cp311-abi3-manylinux_2_28_x86_64.whl")
sha512sums=('8713df6d6ec7cf0bbf23f47342abd71e7d53c5f3a305a1e2233d17a66a8e0560389bf02476badb85d71d62a22de82bd8b25ffaa38ec1cb7081d3d2724a6a1c26')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
