# Maintainer: Gijs Vermeulen <gijsvrm at gmail dot com>
# Contributor: Alexandre Demers <alexandre.f.demers@gmail.com>
# Contributor: Daniel Bermond <dbermond@archlinux.org>

_pkgname=vmaf
pkgbase=lib32-vmaf
# Arch has one package. Here the program is separate from the library.
pkgname=('lib32-vmaf' 'lib32-libvmaf')
pkgver=3.2.1
pkgrel=1
pkgdesc='Perceptual video quality assessment algorithm based on multi-method fusion (32-bit)'
arch=('x86_64')
url='https://github.com/Netflix/vmaf/'
license=('BSD-2-Clause-Patent')
makedepends=(
    'lib32-gcc-libs'
    'lib32-glibc'
    'meson'
    'nasm'
    'vim') # for xxd: without it, the built-in models are silently left out
source=("https://github.com/Netflix/vmaf/archive/v${pkgver}/${_pkgname}-${pkgver}.tar.gz")
sha256sums=('5df7386911bc15fd1ca783132528748d219768ae4fc5f8e0b61184f041648092')

build() {
    # SSE2 math gives the same scores as the 64-bit library, x87 rounding fails test_predict
    export CC='gcc -m32 -msse2 -mfpmath=sse'
    export CXX='g++ -m32 -msse2 -mfpmath=sse'
    export PKG_CONFIG=i686-pc-linux-gnu-pkg-config

    arch-meson --libdir=/usr/lib32 -Denable_avx512='false' "${_pkgname}-${pkgver}/libvmaf" build
    meson compile -C build
}

check() {
    meson test -C build
}

package_lib32-vmaf() {
    depends=(
        'lib32-gcc-libs'
        'lib32-glibc'
        "lib32-libvmaf=${pkgver}")

    meson install -C build --destdir "$pkgdir"
    mv "${pkgdir}/usr/bin/vmaf"{,-32}
    rm -r "${pkgdir}/usr/"{include,lib32}
    install -D -m644 "${_pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

package_lib32-libvmaf() {
    pkgdesc='Perceptual video quality assessment algorithm based on multi-method fusion - library (32-bit)'
    depends=(
        'lib32-gcc-libs'
        'lib32-glibc'
        "${_pkgname}>=${pkgver}")
    provides=("lib32-vmaf=${pkgver}")

    meson install -C build --destdir "$pkgdir"
    rm -r "${pkgdir}/usr/"{bin,include}
    install -D -m644 "${_pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
