# Maintainer: gilcu3
# Contributor: gilcu3
_pkgname=ctranslate2
pkgname=python-$_pkgname-bin
pkgver=4.9.5
pkgrel=1
pkgdesc="CTranslate2 is a C++ and Python library for efficient inference with Transformer models."
arch=('x86_64' 'aarch64')
url="https://github.com/OpenNMT/CTranslate2"
license=('MIT')
provides=("ctranslate2" "python-ctranslate2")
conflicts=('ctranslate2-git' 'python-ctranslate2-git' 'python-ctranslate2')
# The wheel bundles libctranslate2 and libgomp, and its extension module is
# built for one CPython ABI. torch and transformers are only imported by the
# model converters (ct2-*-converter), lazily inside functions.
depends=('glibc' 'libgcc' 'libstdc++' 'python>=3.14' 'python<3.15' 'python-numpy' 'python-yaml')
optdepends=('python-pytorch: model converters (ct2-*-converter)'
            'python-transformers: Hugging Face model converter (ct2-transformers-converter)')
makedepends=('python-installer')
_py=cp314
_wheel_name_x86_64=${_pkgname//-/_}-$pkgver-$_py-${_py}-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
source_x86_64=(https://files.pythonhosted.org/packages/$_py/${_pkgname::1}/$_pkgname/$_wheel_name_x86_64)
_wheel_name_aarch64=${_pkgname//-/_}-$pkgver-$_py-${_py}-manylinux_2_27_aarch64.manylinux_2_28_aarch64.whl
source_aarch64=(https://files.pythonhosted.org/packages/$_py/${_pkgname::1}/$_pkgname/$_wheel_name_aarch64)
noextract=("$_wheel_name_x86_64" "$_wheel_name_aarch64")

package() {
    local _wheel="_wheel_name_${CARCH}"
    python -m installer --destdir="$pkgdir" "$srcdir/${!_wheel}"
}
sha256sums_x86_64=('2640e70e1999e0e15d8565f34e597c19533c2ebe29cef8da503058d548702caf')
sha256sums_aarch64=('884bdd3416079584f1ba9b94ace4016d5b0d5627a1ca9adc50c0c6dcd57ac234')
