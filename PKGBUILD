# Maintainer: banana-bred <j.forer@posteo.net>

pkgname='opencoarrays-mpich'
_name="OpenCoarrays"
pkgver=2.11.0
pkgrel=3
pkgdesc="A transport layer for coarray Fortran compilers, compiled with MPICH."
arch=('x86_64')
url="https://github.com/sourceryinstitute/${_name}"
license=('BSD-3-Clause')
groups=()
depends=('mpich'  'gcc-fortran' 'bash')
makedepends=('cmake')
checkdepends=()
optdepends=()
provides=('opencoarrays')
conflicts=("${pkgname%%-*}" "${pkgname%%-*}"-git "${pkgname}"-git)
replaces=()
backup=()
options=()
install=
changelog=
noextract=()
source=("${_name}-${pkgver}.tar.gz::${url}/releases/download/${pkgver}/${_name}-${pkgver}.tar.gz")
sha256sums=('854d2968fdc4a890c63a44bac075699f66918ddd8c76ab7ab7023ff84511f391')

build() {

  cd "${srcdir}/${_name}-${pkgver}"

  export FC=gfortran
  export CC=gcc

  cmake \
    -B build \
    -DCMAKE_PREFIX_PATH=/opt/mpich \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DMPI_C_COMPILER=/opt/mpich/bin/mpicc \
    -DMPI_Fortran_COMPILER=/opt/mpich/bin/mpifort \
    -DMPIEXEC_EXECUTABLE=/opt/mpich/bin/mpiexec

  cmake --build build
}

check() {

  cd "${srcdir}/${_name}-${pkgver}"
  ctest --test-dir build -j"$(nproc)" --output-on-failure

}

package() {

  cd "${srcdir}/${_name}-${pkgver}/build"

  make DESTDIR="${pkgdir}" install

  install -D -m 644 ../LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

}

# vim: ts=2 sw=2 et :
