# Maintainer: lucas007 <lucaszhou007@163.com>

# kaldi-native-fbank (PyPI wheel): optional feature backend for FunASR's
# `knf` extra (alternative audio feature extractor); not in the official
# repos nor on AMD's whl-next index, so PyPI is the only source. On AUR
# since 2026-12-12; lilac manages version checks and pushes. The
# CPython-ABI-specific wheel URL is rewritten by lilac's pre_build on each
# new PyPI version.

pkgname=python-kaldi-native-fbank
_name=kaldi_native_fbank
pkgver=1.23.3
pkgrel=2
pkgdesc='Kaldi-compatible native fbank feature extractor'
arch=('x86_64')
url='https://github.com/csukuangfj/kaldi-native-fbank'
license=('Apache-2.0')
depends=('python')
makedepends=('python-installer')
provides=("kaldi-native-fbank=$pkgver")
conflicts=('kaldi-native-fbank')
source=("${_name}-${pkgver}-cp314-cp314-manylinux2014_x86_64.whl::https://files.pythonhosted.org/packages/9f/b4/b9d53146fe2891acd7b663e5ea3c4049054503860dff25b5094c65b61d7e/kaldi_native_fbank-1.23.3-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl")
sha512sums=('b1cbd96f320bb10fbb898bfff10427b6c792972226fa1e21aea01e1532e7174420aa38d0648c822e78522494b1ebe1b45ee73d019029b5d02bc3e34768f563b8')

package() {
  python -m installer --destdir="$pkgdir" \
    "$srcdir"/"${_name}-${pkgver}"-cp314-cp314-manylinux2014_x86_64.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp314-cp314-manylinux2014_x86_64.whl \
      "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
