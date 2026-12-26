# Maintainer: Yakov Till <yakov.till@gmail.com>

_pypi='https://files.pythonhosted.org/packages'
_pyname=pyqbdi
pkgname=python-${_pyname}-bin
pkgver=0.12.1
pkgrel=1
pkgdesc='Python bindings for QBDI, a dynamic binary instrumentation framework (prebuilt)'
arch=('x86_64')
url='https://qbdi.quarkslab.com/'
license=('Apache-2.0' 'Apache-2.0 WITH LLVM-exception' 'MIT' 'BSD-3-Clause' 'BSL-1.0')
depends=('glibc' 'libgcc' 'libstdc++.so' 'python')
makedepends=('python-installer')
provides=("python-${_pyname}")
conflicts=("python-${_pyname}")
options=('!debug')

# QBDI's LICENSE.txt names the statically bundled libraries but only links their license
# texts; each uncommon license identifier needs its own file under /usr/share/licenses.
# Versions are the pins in cmake/QBDIDependencies.cmake and cmake/llvm/QBDI_llvm.cmake.
_spdlog_ver=1.15.0
_pybind11_ver=3.0.1
_llvm_ver=19.1.5
source=(
  "spdlog-${_spdlog_ver}-LICENSE::https://raw.githubusercontent.com/gabime/spdlog/v${_spdlog_ver}/LICENSE"
  "pybind11-${_pybind11_ver}-LICENSE::https://raw.githubusercontent.com/pybind/pybind11/v${_pybind11_ver}/LICENSE"
  "llvm-${_llvm_ver}-LICENSE.TXT::https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-${_llvm_ver}/LICENSE.TXT"
)
sha256sums=('4ccecab18d1ff0b61174fe3d6c430541625d3ddb865b0d5887db296f883c76e7'
            '83965b843b98f670d3a85bd041ed4b372c8ec50d7b4a5995a83ac697ba675dcb'
            '8d85c1057d742e597985c7d4e6320b015a9139385cff4cbae06ffc0ebe89afee')
sha256sums_x86_64=('90dff2fca93e590ded7dce192ad23417c6c336abd70dec16d46235ff82b7d28c')

_whl="pyqbdi-${pkgver}-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl"
noextract=("${_whl}")
source_x86_64=("${_whl}::${_pypi}/cp314/p/pyqbdi/${_whl}")

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_pyname}/json" | jq -r '.info.version'
}

check() {
  local tmp
  tmp=$(mktemp -d)
  python -m zipfile -e "${srcdir}/${_whl}" "${tmp}"
  PYTHONPATH="${tmp}" python -c 'import pyqbdi'
  rm -rf "${tmp}"
}

package() {
  python -m installer --destdir="${pkgdir}" "${srcdir}/${_whl}"

  local site
  site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  cp -a "${pkgdir}${site}/pyqbdi-${pkgver}.dist-info/licenses/." \
      "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -m644 "${srcdir}/spdlog-${_spdlog_ver}-LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-spdlog.txt"
  install -m644 "${srcdir}/pybind11-${_pybind11_ver}-LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-pybind11.txt"
  install -m644 "${srcdir}/llvm-${_llvm_ver}-LICENSE.TXT" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-LLVM.txt"
}
