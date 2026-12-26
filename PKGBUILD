# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=intel-seapi
pkgver=17.01.28
pkgrel=7
pkgdesc='Intel Single Event API (Intel SEAPI)'
arch=('x86_64')
url='https://github.com/intel/IntelSEAPI/'
license=('BSD-3-Clause' 'GPL-2.0-only')
depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'python'
    'sh')
makedepends=(
    'cmake')
source=("https://github.com/intel/IntelSEAPI/archive/${pkgver}/${pkgname}-${pkgver}.tar.gz"
        '010-intel-seapi-git-cmake-config.patch'
        '020-intel-seapi-fix-linking.patch'
        '030-intel-seapi-python3-fix.patch')
sha256sums=('57020dfa8b5c1a62a3700e0c93a60011a42b6ec4b80824510aaaa830a256c76b'
            '59233d59e88e24b30d3c90e0f800d532f793a131f87ed1ea9eeed3e1f5b854dc'
            '07391bc1ac9753bd14e7174a57fad67de75ba9b7a94db26757806b82ff496b6d'
            'abcd256300eded74cf8e616317496edc2cd990a7f367cfabcc6f0562fbd968b4')

prepare() {
    patch -d "IntelSEAPI-${pkgver}" -Np1 -i "${srcdir}/010-intel-seapi-git-cmake-config.patch"
    patch -d "IntelSEAPI-${pkgver}" -Np1 -i "${srcdir}/020-intel-seapi-fix-linking.patch"
    patch -d "IntelSEAPI-${pkgver}" -Np1 -i "${srcdir}/030-intel-seapi-python3-fix.patch"
}

build() {
    # fix warning: "_FORTIFY_SOURCE" redefined
    # note: upstream forces _FORTIFY_SOURCE=2
    export CFLAGS="${CFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    export CXXFLAGS="${CXXFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    
    export CFLAGS+=' -ffat-lto-objects'
    export CXXFLAGS+=' -ffat-lto-objects'
    
    cd "IntelSEAPI-${pkgver}"
    python ./buildall.py --force_bits 64
}

package() {
    make -C "IntelSEAPI-${pkgver}/build_linux/64" DESTDIR="$pkgdir" install
    
    # library
    mv "${pkgdir}/usr/bin/libIntelSEAPI64.so" "${pkgdir}/usr/lib"
    
    # python
    local _sitepkgs
    _sitepkgs="$(python -c 'import site; print(site.getsitepackages()[0])')"
    install -d -m755 "${pkgdir}/${_sitepkgs}"
    mv "${pkgdir}/usr/runtool" "${pkgdir}${_sitepkgs}/intel_seapi"
cat <<__EOF__ >"${pkgdir}/usr/bin/sea_runtool"
#!/bin/sh

python "${_sitepkgs}/intel_seapi/sea_runtool.py" "$@"
__EOF__
    chmod a+x "${pkgdir}/usr/bin/sea_runtool"
    ln -s sea_runtool "${pkgdir}/usr/bin/isea.sh"
    
    # cleanup
    rm "${pkgdir}/usr/README.txt"
    
    # license
    cd "${srcdir}/IntelSEAPI-${pkgver}/ittnotify/src/ittnotify"
    install -D -m644 LICENSE.BSD -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
