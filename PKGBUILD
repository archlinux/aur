# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=livekit-local-inference
pkgname=python-$_name
_py=cp314
pkgver=0.3.2
pkgrel=1
pkgdesc='LiveKit on-device inference (end-of-turn detector + streaming VAD).'
arch=('x86_64' 'aarch64')
url="https://pypi.org/project/$_name"
license=('Apache-2.0' 'LicenseRef-LiveKit-Model')
depends=('python'
         'glibc'
         'libgcc'
         'libstdc++')
makedepends=('python-installer')
source_x86_64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_name//-/_}-$pkgver-$_py-$_py-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_name//-/_}-$pkgver-$_py-$_py-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl")
noextract=("${_name//-/_}-$pkgver-$_py-$_py-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl"
           "${_name//-/_}-$pkgver-$_py-$_py-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl")
sha256sums_x86_64=('30828351b300508ba3da3a83524644266305facc43d477ec9d0dc5e55278b560')
sha256sums_aarch64=('9322a62f2023c31bfebe8ecb12e044b550e12754d62689556bac1129b915a5fb')

package() {
  python -m installer --destdir="$pkgdir" *.whl
  install -Dm644 "$pkgdir"/usr/lib/python*/site-packages/${_name//-/_}-$pkgver.dist-info/licenses/{LICENSE,MODEL_LICENSE} -t "$pkgdir"/usr/share/licenses/$pkgname/
}
