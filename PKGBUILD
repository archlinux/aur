# Maintainer: lucas007 <lucaszhou007@163.com>

# mineru-magika provides the same `magika` module as AUR's python-magika but
# uses a caller-managed ONNX Runtime (MinerU's ROCm provider). They conflict.
pkgname=python-mineru-magika
_name=mineru_magika
pkgver=1.0.3
pkgrel=1
pkgdesc='Magika 1.0.3 fork with caller-managed ONNX Runtime (MinerU dependency)'
arch=('any')
url='https://github.com/opendatalab/magika'
license=('Apache-2.0')
depends=('python' 'python-click' 'python-onnxruntime-rocm')
makedepends=('python-installer' 'python-wheel')
conflicts=('python-magika')
source=("https://files.pythonhosted.org/packages/5e/b6/8edeeeb341087fd3ae3483ba70deb87121f59261ce738786eee5bf312b89/mineru_magika-1.0.3-py3-none-any.whl")
sha512sums=('d1c766c90d1e731e2ca68a0f1421e0a8d0d36db468676f8e8eaf63cbf6730315a4bbe442da479dd21acb8b422601dfdaae751a55a3109497af57e65cda8a5338')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
