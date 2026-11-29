# Maintainer : Daniel Bermond <dbermond@archlinux.org>
# Contributor: Micah Chambers <micahc.vt@gmail.com>

pkgbase=caffe
pkgname=(
    'caffe'
    'caffe-doc')
pkgver=1.0
pkgrel=21
pkgdesc='A deep learning framework made with expression, speed, and modularity in mind (cpu only)'
arch=('x86_64')
url='https://caffe.berkeleyvision.org/'
license=('BSD-2-Clause')
makedepends=(
    'abseil-cpp'
    'boost'
    'boost-libs'
    'doxygen'
    'gflags'
    'ghostscript'
    'google-glog'
    'hdf5'
    'leveldb'
    'lmdb'
    'openblas'
    'opencv'
    'protobuf'
    'python'
    'python-numpy'
    'python-pandas'
    'python-protobuf' # for satisfying namcap
    'python-pydot' # for satisfying namcap
    'python-scikit-image' # for satisfying namcap
    'python-scipy' # for satisfying namcap
    'python-six' # for satisfying namcap
    'texlive-core'
    'texlive-fontutils'
    'texlive-latexextra')
source=("https://github.com/BVLC/caffe/archive/${pkgver}/caffe-${pkgver}.tar.gz"
        'Makefile.config'
        '010-caffe-support-opencv-4-and-5.patch'
        '020-caffe-support-boost-1.89-and-protobuf-22.0.patch'
        '030-caffe-support-glog-0.7.patch')
sha256sums=('71d3c9eb8a183150f965a465824d01fe82826c22505f7aa314f700ace03fa77f'
            '207ee8a7aa7fcd98e2962b6551950b02e22a2c1c5a26b61298db39ba2381b49e'
            '1bd05eecd32e9470e65853fae1dbb81029cf859f8277a260e7213da21b3f572a'
            'dfb4640680ad1b78aa842a9fa4d5f241f09814b996a328f575665b29d28a8a70'
            'f49303e48c8f289bfe55e3999c925acec2de0b98d378fc7d4ecee6bc2be8dec2')

prepare() {
    cp -af Makefile.config "caffe-${pkgver}"
    
    patch -d "caffe-${pkgver}" -Np1 -i "${srcdir}/010-caffe-support-opencv-4-and-5.patch"
    patch -d "caffe-${pkgver}" -Np1 -i "${srcdir}/020-caffe-support-boost-1.89-and-protobuf-22.0.patch"
    patch -d "caffe-${pkgver}" -Np1 -i "${srcdir}/030-caffe-support-glog-0.7.patch"
}

build() {
    make -C "caffe-${pkgver}" all pycaffe test
    rm -rf  "caffe-${pkgver}/doxygen"
    make -C "caffe-${pkgver}" docs distribute
}

check() {
    make -C "caffe-${pkgver}" runtest
}

package_caffe() {
    depends=(
        'abseil-cpp'
        'boost-libs'
        'gflags'
        'glibc'
        'google-glog'
        'hdf5'
        'leveldb'
        'libgcc'
        'libstdc++'
        'lmdb'
        'openblas'
        'opencv'
        'protobuf'
        'python'
        'python-numpy'
        'python-pandas')
    optdepends=(
        'python-protobuf: for Python bindings'
        'python-pydot: for Python bindings'
        'python-pydotplus: for draw_net.py executable'
        'python-scikit-image: for Python bindings'
        'python-scipy: for Python bindings'
        'python-six: for Python bindings')
    provides=('caffe-cpu')
    conflicts=('caffe-cpu')
    replaces=('caffe-cpu')
    
    local _pyver
    _pyver="$(python -c 'import sys; print("%s.%s" %sys.version_info[0:2])')"
    
    install -d -m755 "${pkgdir}/usr"/{bin,include,lib/python"$_pyver"/site-packages}
    
    # binaries
    install -m755 "caffe-${pkgver}/distribute/bin"/* "${pkgdir}/usr/bin"
    
    # library
    local _sover
    local _sover_full
    _sover="$(find "caffe-${pkgver}/distribute/lib" -type f -name "libcaffe.so.*.*.*" | sed 's|.*\.so\.||;s|\..*||')"
    _sover_full="$(find "caffe-${pkgver}/distribute/lib" -type f -name "libcaffe.so.*.*.*" | sed 's|.*\.so\.||')"
    cp -dr --no-preserve='ownership' "caffe-${pkgver}/distribute/lib"/libcaffe.so* "${pkgdir}/usr/lib"
    ln -s "libcaffe.so.${_sover_full}" "${pkgdir}/usr/lib/libcaffe.so.${_sover}"
    chmod 644 "${pkgdir}/usr/lib"/libcaffe.so.*.*.*
    
    # headers
    cp -dr --no-preserve='ownership' "caffe-${pkgver}/distribute/include" "${pkgdir}/usr"
    
    # python
    install -D -m755 "caffe-${pkgver}/distribute/python"/*.py "${pkgdir}/usr/bin"
    cp -dr --no-preserve='ownership' "caffe-${pkgver}/distribute/python/caffe" "${pkgdir}/usr/lib/python${_pyver}/site-packages"
    
    # proto
    install -D -m644 "caffe-${pkgver}/distribute/proto/caffe.proto" -t "${pkgdir}/usr/share/caffe"
    
    # license
    install -D -m644 "caffe-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

package_caffe-doc() {
    pkgdesc="$(sed 's/)/, documentation)/' <<< "$pkgdesc")"
    arch=('any')
    
    install -d -m755 "${pkgdir}/usr/share/doc"
    cp -dr --no-preserve='ownership' "caffe-${pkgver}/doxygen/html" "${pkgdir}/usr/share/doc/caffe"
    install -D -m644 "caffe-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
