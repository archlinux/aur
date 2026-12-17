# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

declare -Ag _arch=(
  ['aarch64']='aarch64'
  ['powerpc64le']='ppc64le'
  ['riscv64']='riscv64'
  ['x86_64']='x86_64'
)

_pkgname="vsearch"
pkgname="${_pkgname}-bin"
pkgver=2.33.0
pkgrel=1
pkgdesc="Versatile open-source tool for microbiome analysis. https://doi.org/10.7717/peerj.2584"
arch=(
  "${!_arch[@]}"
)
url="https://github.com/torognes/${_pkgname}"
license=(
  'BSD-2-Clause OR GPL-3.0-only'
)
depends=(
  'glibc'
  # 'libgcc'
  'libstdc++'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
for _carch in "${!_arch[@]}"; do
  eval "
source_${_carch}=(
  '${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-${_arch[${_carch}]}.tar.gz'
)"
done
sha256sums_aarch64=('b5be6437501c5c545997b6bf10b4ced9fc45d26b2675c1e097d4a758672ac977')
sha256sums_riscv64=('c22ffc5df7e7b12933c9308c5d59b03c6b3eaedf6920c28a3c589ec5063bad8b')
sha256sums_x86_64=('7e24c6f66eac2b85fbc4006611b09e4cc0857a530a2ad6c785fe473cb56db6dd')
sha256sums_powerpc64le=('78425c62f7232377979865a5b8161a2f03aa460a3e1bfcbbe1fef1383909458c')

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}-linux-${_arch[${CARCH}]}"
  install -vd "${pkgdir}/usr/share"
  cp -va --no-preserve=ownership "bin" -t "${pkgdir}/usr" 
  cp -va --no-preserve=ownership "man" -t "${pkgdir}/usr/share" 

  install -vDm644 "README.md" -t "${pkgdir}/usr/share/doc/${_pkgname}"
  install -vDm644 "LICENSE.txt" "LICENSE_GNU_GPL3.txt" -t "${pkgdir}/usr/share/licenses/${_pkgname}"
}
