# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pypiname="gurobipy"
pkgname="python-${_pypiname}"
_py=3.14
pkgver=14.0.0
pkgrel=1
pkgdesc="State-of-the-art solver for mathematical programming (Python bindings)"
arch=(
  'aarch64'
  'x86_64'
)
url="https://www.gurobi.com/products/gurobi-optimizer"
license=(
  'custom:Gurobi EULA'
)
depends=(
  'glibc'
  "gurobi>=${pkgver}"
  "python>=${_py}"
)
makedepends=(
  'python-installer'
)
optdepends=(
  'python-numpy: create a new optimization model'
)
source_aarch64=(
  "https://files.pythonhosted.org/packages/cp${_py//./}/${_pypiname::1}/${_pypiname}/${_pypiname//-/_}-${pkgver}-cp${_py//./}-cp${_py//./}-manylinux_2_26_aarch64.whl"
)
source_x86_64=(
  "https://files.pythonhosted.org/packages/cp${_py//./}/${_pypiname::1}/${_pypiname}/${_pypiname//-/_}-${pkgver}-cp${_py//./}-cp${_py//./}-manylinux2014_x86_64.manylinux_2_17_x86_64.whl"
)
noextract=(
  "${source_aarch64[@]##*/}"
  "${source_x86_64[@]##*/}"
)
sha256sums_aarch64=('0b959565b0f494b9b2cb3b8085810a588e2eeda667aad96476a5829a11ab3202')
sha256sums_x86_64=('a45440e4bfb9461c60d2f0d623477e4f18d03ab746fe27b476f9a3740315220c')

package() {
  local site_packages="$(python -c "import site; print(site.getsitepackages()[0])")"
  local source_array="source_${CARCH}[0]"
  local source_url="${!source_array}"
  local source_artifact="${source_url##*/}"

  cd "${srcdir}"
  python -m installer --destdir="${pkgdir}" "${source_artifact}"

  install -vd "${pkgdir}/usr/share/licenses"
  ln -vsf "${site_packages}/${_pypiname}-${pkgver}.dist-info/licenses" \
    "${pkgdir}/usr/share/licenses/${pkgname}"
}
