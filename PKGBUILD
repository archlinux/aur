# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=azure-cognitiveservices-speech
pkgname=python-$_name
pkgver=1.53.2
pkgrel=1
pkgdesc='Microsoft Cognitive Services Speech SDK for Python.'
arch=('x86_64' 'aarch64')
url='https://pypi.org/project/azure-cognitiveservices-speech'
license=('LicenseRef-Microsoft')
depends=('python'
         'python-azure-core'
         'glibc'
         'libgcc'
         'libstdc++'
         'util-linux-libs'
         'alsa-lib'
         'gstreamer'
         'glib2'
         'libunwind'
         'libelf'
         'libffi'
         'pcre2'
         'xz'
         'zlib'
         'zstd'
         'bzip2')
makedepends=('python-installer')
source_x86_64=("https://files.pythonhosted.org/packages/py3/${_name:0:1}/$_name/${_name//-/_}-$pkgver-py3-none-manylinux1_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/py3/${_name:0:1}/$_name/${_name//-/_}-$pkgver-py3-none-manylinux2014_aarch64.whl")
noextract=("${_name//-/_}-$pkgver-py3-none-manylinux1_x86_64.whl"
           "${_name//-/_}-$pkgver-py3-none-manylinux2014_aarch64.whl")
sha256sums_x86_64=('db3aef790e556adb3227d33e32d0b86893d245e55787a5d811f91ef3475cf4be')
sha256sums_aarch64=('1397c3fe9754c985e64f3aa0c6f6f184545dedb149f2714a6e4820adddf90fd1')

package() {
  python -m installer --destdir="$pkgdir" *.whl
  install -Dm644 "$pkgdir"/usr/lib/python*/site-packages/${_name//-/_}-$pkgver.dist-info/licenses/licensefiles/speech/LICENSE.md -t "$pkgdir"/usr/share/licenses/$pkgname/
}
