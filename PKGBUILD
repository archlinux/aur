# Maintainer:  Patrick Klein <patrick@libklein.com>
# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Marcos M. Raimundo <marcosmrai@gmail.com>

pkgbase="gurobi"
pkgname=(
  "${pkgbase}"
  "java-${pkgbase}"
  "r-${pkgbase}"
)
pkgver=14.0.0
_pkgver="${pkgver%.*}"
pkgrel=1
pkgdesc="State-of-the-art solver for mathematical programming"
declare -Ag _arch=(
  ['aarch64']='armlinux64'
  ['x86_64']='linux64'
)
arch=(
  "${!_arch[@]}"
)
url="https://www.gurobi.com/products/gurobi-optimizer"
license=(
  'custom:Gurobi EULA'
)
makedepends=(
  'r'
)
_pkgsrc="${pkgbase}${pkgver//.}"
for _carch in "${!_arch[@]}"; do
  eval "
source_${_carch}=(
  'https://packages.gurobi.com/${_pkgver}/${pkgbase}${pkgver}_${_arch[${_carch}]}.tar.gz'
)"
done
md5sums_aarch64=('a79259cc15e657e5bde47f2bf6881b4d')
md5sums_x86_64=('520544c3d3fc23d1fb7693cd144323a8')
b2sums_aarch64=('34ae24a0c4391d333d8602fcc67780dbee7ff2ac07c977a269ce5cd192b8fff31df5498630f37b615df1f9c71ec3cb807854a7c123fc7c2e6d572bf4dcc9174d')
b2sums_x86_64=('421208c73789df7a47ee3eca064a6f8b034b0b9310110942e7bae583a0e65c16b9f096f4efbf4c7677b11f9763554b10a9539b63ee1523843ebef9361f4d484d')

build() {
  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/src/build"
  make C++FLAGS="${CXXFLAGS} -fPIC"

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/R"
  mkdir -p "build"
  R CMD INSTALL "${pkgbase}"*.tar.gz -l ./"build"
}

package_gurobi() {
  depends=(
    'glibc'
  )
  optdepends=(
    "java-${pkgbase}: Java bindings"
    "matlab-${pkgbase}: MATLAB bindings"
    'python-gurobipy: Python bindings'
    "r-${pkgbase}: R bindings"
  )
  # provides=(
  #   "lib${pkgbase}.so"
  # )
  install="${pkgbase}.install"

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}"
  install -vd "${pkgdir}/usr"
  cp -va --no-preserve=ownership -t "${pkgdir}/usr" \
    "bin" "include"

  install -vd "${pkgdir}/usr/lib"
  find "lib" -type f,l -name 'lib*.so*' ! -name "libGurobiJni${_pkgver//.}.so" -exec \
    cp -va --no-preserve=ownership "{}" "${pkgdir}/usr/{}" \;

  install -vDm644 "EULA.pdf" "${pkgdir}/usr/share/licenses/${pkgbase}/EULA.pdf"

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/src/build"
  install -vDm644 "libgurobi_c++.a" "${pkgdir}/usr/lib/libgurobi_g++8.5.a"

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/examples"
  install -vd "${pkgdir}/usr/share/doc/${pkgbase}/examples"
  cp -va --no-preserve=ownership -t "${pkgdir}/usr/share/doc/${pkgbase}/examples" \
    "build" "c" "c#" "c++" "data" "python" "vb"

  cd "${pkgdir}/usr/lib"
  for lib in lib*.so.*; do
    ln -vsf "${lib}" "${lib%.[0-9]*.[0-9]*.[0-9]*}"
    ln -vsf "${lib}" "${lib%.[0-9]*.[0-9]*}"
  done

  ln -vsf "libgurobi_g++8.5.a" "libgurobi_c++.a"
  ln -vsf "libgurobi.so.${pkgver}" "libgurobi${pkgver//./}.so"
}

package_java-gurobi() {
  pkgdesc+=" (Java bindings)"
  depends=(
    "${pkgbase}>=${pkgver}-${pkgrel}"
    'glibc'
    'java-runtime-headless<=21'
    'java-runtime-headless>=8'
  )

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/lib"
  find . -type f -name '*.jar' -exec \
    install -vDm644 "{}" "${pkgdir}/usr/share/java/${pkgbase}/{}" \;

  install -vd "${pkgdir}/usr/lib"
  cp -va --no-preserve=ownership -t "${pkgdir}/usr/lib" \
    "libGurobiJni${_pkgver//.}.so"

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/examples"
  install -vd "${pkgdir}/usr/share/doc/${pkgbase}/examples"
  cp -va --no-preserve=ownership -t "${pkgdir}/usr/share/doc/${pkgbase}/examples" \
    "java"
}

package_r-gurobi() {
  pkgdesc+=" (R bindings)"
  license+=(
    'LGPL-2.1-only'
  )
  depends=(
    "${pkgbase}>=${pkgver}-${pkgrel}"
    'glibc'
    'r>=4.5.0'
    'r-slam>=0.1_9'
  )

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/R"
  install -vd "${pkgdir}/usr/lib/R/library"
  cp -vaT --no-preserve=ownership "build" "${pkgdir}/usr/lib/R/library"

  cd "${srcdir}/${_pkgsrc}/${_arch[${CARCH}]}/examples"
  install -vd "${pkgdir}/usr/share/doc/${pkgbase}/examples"
  cp -va --no-preserve=ownership -t "${pkgdir}/usr/share/doc/${pkgbase}/examples" \
    "R"
}
