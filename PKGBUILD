# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgbase=caffe-cuda-git
pkgname=(
    'caffe-cuda-git'
    'caffe-cuda-doc-git')
pkgver=1.0.r136.g9b8915401
pkgrel=6
pkgdesc='A deep learning framework made with expression, speed, and modularity in mind (with cuda support, git version)'
arch=('x86_64')
url='https://caffe.berkeleyvision.org/'
license=('BSD-2-Clause')
makedepends=(
    'abseil-cpp'
    'boost'
    'boost-libs'
    'cuda'
    'doxygen'
    'gflags'
    'ghostscript'
    'git'
    'google-glog'
    'hdf5'
    'leveldb'
    'lmdb'
    'nccl'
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
checkdepends=('nvidia-utils')
source=('git+https://github.com/BVLC/caffe.git'
        'Makefile.config'
        '010-caffe-support-opencv-4-and-5.patch'
        '020-caffe-support-boost-1.89-and-protobuf-22.0.patch'
        '030-caffe-support-glog-0.7.patch'
        '040-caffe-support-cuda13.patch'
        '050-caffe-fix-cuda-context-cleanup.patch')
sha256sums=('SKIP'
            '1563f3154b77a20d0e7967fffae486305c9091ee61ad77b35399a0ec06b80e75'
            'b5dc4d97cfd1ca8f01b9496d7d2c00360c9fc7069979bab1dc9fa6c8da8c9f2f'
            'ded69a10b56d922e039a6742052356cbc1875e112ee44b906f4cc9ed1608b275'
            '6825b8683663a09e955d5283ae70b1995f1907212c97b9a2199b7b7225775044'
            '4d8d669436f2b6a66e88474e198e5bff7d02153dd7fef278d1f6d0a8b2917b09'
            '16d06aed46710dc4751ffe37968a364d4727cc680705d8f21654309f05331c7f')

prepare() {
    cp -af Makefile.config caffe
    
    patch -d caffe -Np1 -i "${srcdir}/010-caffe-support-opencv-4-and-5.patch"
    patch -d caffe -Np1 -i "${srcdir}/020-caffe-support-boost-1.89-and-protobuf-22.0.patch"
    patch -d caffe -Np1 -i "${srcdir}/030-caffe-support-glog-0.7.patch"
    patch -d caffe -Np1 -i "${srcdir}/040-caffe-support-cuda13.patch"
    patch -d caffe -Np1 -i "${srcdir}/050-caffe-fix-cuda-context-cleanup.patch"
}

pkgver() {
    git -C caffe describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    make -C caffe all pycaffe test
    rm -rf  caffe/doxygen
    make -C caffe docs distribute
}

check() {
    make -C caffe runtest
}

package_caffe-cuda-git() {
    depends=(
        'abseil-cpp'
        'boost-libs'
        'cuda'
        'gflags'
        'glibc'
        'google-glog'
        'hdf5'
        'leveldb'
        'libgcc'
        'libstdc++'
        'lmdb'
        'nccl'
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
    provides=('caffe' 'caffe-cuda' 'caffe-git')
    conflicts=('caffe')
    
    local _pyver
    _pyver="$(python -c 'import sys; print("%s.%s" %sys.version_info[0:2])')"
    
    install -d -m755 "${pkgdir}/usr"/{bin,include,lib/python"$_pyver"/site-packages}
    
    # binaries
    install -m755 caffe/distribute/bin/* "${pkgdir}/usr/bin"
    
    # library
    local _sover
    local _sover_full
    _sover="$(find caffe/distribute/lib -type f -name "libcaffe.so.*.*.*" | sed 's|.*\.so\.||;s|\..*||')"
    _sover_full="$(find caffe/distribute/lib -type f -name "libcaffe.so.*.*.*" | sed 's|.*\.so\.||')"
    cp -dr --no-preserve='ownership' caffe/distribute/lib/libcaffe.so* "${pkgdir}/usr/lib"
    ln -s "libcaffe.so.${_sover_full}" "${pkgdir}/usr/lib/libcaffe.so.${_sover}"
    chmod 644 "${pkgdir}/usr/lib"/libcaffe.so.*.*.*
    
    # headers
    cp -dr --no-preserve='ownership' caffe/distribute/include "${pkgdir}/usr"
    
    # python
    install -D -m755 caffe/distribute/python/*.py "${pkgdir}/usr/bin"
    cp -dr --no-preserve='ownership' caffe/distribute/python/caffe "${pkgdir}/usr/lib/python${_pyver}/site-packages"
    
    # proto
    install -D -m644 caffe/distribute/proto/caffe.proto -t "${pkgdir}/usr/share/caffe"
    
    # license
    install -D -m644 caffe/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

package_caffe-cuda-doc-git() {
    pkgdesc="$(sed 's/\(git[[:space:]]version\)/documentation, \1/' <<< "$pkgdesc")"
    arch=('any')
    provides=('caffe-doc' 'caffe-doc-git')
    conflicts=('caffe-doc')
    
    install -d -m755 "${pkgdir}/usr/share/doc"
    cp -dr --no-preserve='ownership' caffe/doxygen/html "${pkgdir}/usr/share/doc/caffe"
    install -D -m644 caffe/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
