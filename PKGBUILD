# Maintainer: lucas007 <lucaszhou007@163.com>

# kaldi-native-fbank (PyPI wheel): optional feature backend for FunASR's
# `knf` extra (alternative audio feature extractor); not in the official
# repos nor on AMD's whl-next index, so PyPI is the only source. On AUR
# since 2026-12-12; lilac manages version checks and pushes. The
# CPython-ABI-specific wheel URL is rewritten by lilac's pre_build on each
# new PyPI version.

pkgname=python-kaldi-native-fbank
_name=kaldi_native_fbank
pkgver=1.24.0
pkgrel=1
pkgdesc='Kaldi-compatible native fbank feature extractor'
arch=('x86_64')
url='https://github.com/csukuangfj/kaldi-native-fbank'
license=('Apache-2.0')
depends=('python')
makedepends=('python-installer')
provides=("kaldi-native-fbank=$pkgver")
conflicts=('kaldi-native-fbank')
source=("${_name}-${pkgver}-cp314-cp314-manylinux2014_x86_64.whl::https://files.pythonhosted.org/packages/ab/08/e378b61e1839ea5bed3075163a97a940576f1e0c211d7d6ef8ced766d4e6/kaldi_native_fbank-1.24.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl")
sha512sums=('a255963fc557be6dcf6daa8ad5f1a8eaf6db4e021eacd59fbf14db647ea777064aee0d30542c65ecdaf7cb2a4cb921f1b414eed4e18ab18b63e3c3f3427815eb')

package() {
  python -m installer --destdir="$pkgdir" \
    "$srcdir"/"${_name}-${pkgver}"-cp314-cp314-manylinux2014_x86_64.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp314-cp314-manylinux2014_x86_64.whl \
      "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
