# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=intel-seapi-git
pkgver=17.01.28.r41.g61c271d
pkgrel=1
pkgdesc='Intel Single Event API (Intel SEAPI) (git version)'
arch=('x86_64')
url='https://github.com/intel/IntelSEAPI/'
license=('BSD-3-Clause' 'GPL-2.0-only')
depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'python'
    'python-protobuf'
    'sh')
makedepends=(
    'cmake'
    'git')
provides=('intel-seapi')
conflicts=('intel-seapi')
source=('git+https://github.com/intel/IntelSEAPI.git'
        '010-intel-seapi-git-cmake-config.patch'
        '020-intel-seapi-fix-linking.patch'
        '030-intel-seapi-python3-fix.patch')
sha256sums=('SKIP'
            '546bc1a2768a67f2e3db57bc8f24eae051d3b0e62f7f057155a1a10243216e0c'
            'e34fe0b26feac0697c026b90c299170f0a992618375718001607c53e1cf3807a'
            '36f4c7f8ef3fe4c36a597e371e023e6260a481a56900e709cd1b1d19dafada9d')

prepare() {
    patch -d IntelSEAPI -Np1 -i "${srcdir}/010-intel-seapi-git-cmake-config.patch"
    patch -d IntelSEAPI -Np1 -i "${srcdir}/020-intel-seapi-fix-linking.patch"
    patch -d IntelSEAPI -Np1 -i "${srcdir}/030-intel-seapi-python3-fix.patch"
}

pkgver() {
    git -C IntelSEAPI describe --long --tags --abbrev='7' | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//;s/,//'
}

build() {
    # fix warning: "_FORTIFY_SOURCE" redefined
    # note: upstream forces _FORTIFY_SOURCE=2
    export CFLAGS="${CFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    export CXXFLAGS="${CXXFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    
    export CFLAGS+=' -ffat-lto-objects'
    export CXXFLAGS+=' -ffat-lto-objects'
    
    cd IntelSEAPI
    python ./buildall.py --force_bits 64
}

package() {
    make -C IntelSEAPI/build_linux/64 DESTDIR="$pkgdir" install
    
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
    rm "${pkgdir}/usr"/{isea.sh,README.txt}
    
    # license
    install -D -m644 IntelSEAPI/ittnotify/src/ittnotify/LICENSE.BSD -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
