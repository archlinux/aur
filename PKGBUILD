# Maintainer: Yakov Till <yakov.till@gmail.com>

_pypi='https://files.pythonhosted.org/packages'
_pyname=triton-library
pkgname=python-${_pyname}-bin
pkgver=1.0.0rc4
pkgrel=1
pkgdesc='Dynamic binary analysis library (Triton Python bindings, prebuilt)'
arch=('x86_64')
url='https://triton-library.github.io/'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++.so' 'python')
makedepends=('python-installer')
provides=("python-${_pyname}")
# python-triton (OpenAI's GPU compiler) owns a directory package named triton that
# shadows this package's triton extension module, so both cannot be importable together.
conflicts=("python-${_pyname}" 'python-triton')
options=('!debug')

_whl="triton_library-${pkgver}-cp314-cp314-manylinux_2_34_x86_64.whl"
noextract=("${_whl}")
source_x86_64=("${_whl}::${_pypi}/cp314/t/triton_library/${_whl}")
sha256sums_x86_64=('59b007854dd231cec804c12c5345790710eff2adba76d7a0673b177551f507bf')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_pyname}/json" | jq -r '.info.version'
}

check() {
  local tmp
  tmp=$(mktemp -d)
  python -m zipfile -e "${srcdir}/${_whl}" "${tmp}"
  PYTHONPATH="${tmp}" python -c 'import triton; assert hasattr(triton, "TritonContext")'
  rm -rf "${tmp}"
}

package() {
  python -m installer --destdir="${pkgdir}" "${srcdir}/${_whl}"

  local site
  site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  cp -a "${pkgdir}${site}/triton_library-${pkgver}.dist-info/licenses/." \
      "${pkgdir}/usr/share/licenses/${pkgname}/"
}
