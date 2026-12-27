# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgbase=qhotkey
pkgname=(
    'qhotkey-qt6'
    'qhotkey-qt5')
pkgver=1.5.0
pkgrel=6
pkgdesc='Library for creating global shortcut/hotkey for desktop Qt6 applications'
arch=('x86_64')
url='https://github.com/Skycoder42/QHotkey/'
license=('BSD-3-Clause')
makedepends=(
    'cmake'
    'git'
    'libx11'
    'qt5-base'
    'qt5-x11extras'
    'qt6-base')
source=("git+https://github.com/Skycoder42/QHotkey.git#tag=${pkgver}")
sha256sums=('e1fb26c053278684cff8bd112805b62ed6374338ec9d8cb8113276f02b51b91e')

prepare() {
    git -C QHotkey cherry-pick --no-commit bb630252684d3556b79ac7a521616692f348fcf7 # fix segfault under Wayland
    git -C QHotkey cherry-pick --no-commit 8f90bdf90c0f98f639bcff6c49d8da80ad4b31ea # update cmake minimium 3.1 -> 3.5
    git -C QHotkey cherry-pick --no-commit 4e3a244d87f1f7e741e1395f2ffe825f3a8ada45 # update cmake minimium 3.5 -> 3.10
    git -C QHotkey cherry-pick --no-commit 6c0e98492c59206139f8490706aadeb8ed033057 # add compatibility with QT_NO_KEYWORDS macro
}

build() {
    local -a _common_opts=(
        '-GUnix Makefiles' \
        '-DCMAKE_BUILD_TYPE:STRING=None'
        '-DCMAKE_INSTALL_PREFIX:PATH=/usr'
        '-DBUILD_SHARED_LIBS:BOOL=ON'
        '-Wno-author')
    
    cmake -B build-qt6 -S QHotkey \
        -DCMAKE_INSTALL_INCLUDEDIR:PATH='include/qhotkey-qt6' \
        -DCMAKE_INSTALL_LIBDIR:PATH='lib/qhotkey-qt6' \
        -DQT_DEFAULT_MAJOR_VERSION:STRING='6' \
        "${_common_opts[@]}"
    cmake --build build-qt6
    
    cmake -B build-qt5 -S QHotkey \
        -DCMAKE_INSTALL_INCLUDEDIR:PATH='include/qhotkey-qt5' \
        -DCMAKE_INSTALL_LIBDIR:PATH='lib/qhotkey-qt5' \
        "${_common_opts[@]}"
    cmake --build build-qt5
}

package_qhotkey-qt6() {
    depends=(
        'glibc'
        'libgcc'
        'libstdc++'
        'libx11'
        'qt6-base')
    
    DESTDIR="$pkgdir" cmake --install build-qt6
    install -D -m644 QHotkey/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
    
    # create symlinks on the default paths, for the Qt6 library to be the default one
    
    install -d -m755 "${pkgdir}/usr/lib/cmake"
    ln -sr "${pkgdir}/usr/lib/qhotkey-qt6/cmake/QHotkey" "${pkgdir}/usr/lib/cmake/QHotkey"
    
    local _file
    while read -r -d '' _file
    do
        ln -s "qhotkey-qt6/${_file##*/}" "${pkgdir}/usr/include/${_file##*/}"
    done < <(find "${pkgdir}/usr/include/qhotkey-qt6" -mindepth 1 -maxdepth 1 -print0)
    
    while read -r -d '' _file
    do
        ln -s "qhotkey-qt6/${_file##*/}" "${pkgdir}/usr/lib/${_file##*/}"
    done < <(find -L "${pkgdir}/usr/lib/qhotkey-qt6" -mindepth 1 -maxdepth 1 -type f -print0)
}

package_qhotkey-qt5() {
    pkgdesc="$(sed '/Qt6/s/6/5/' <<< "$pkgdesc")"
    depends=(
        'glibc'
        'libgcc'
        'libstdc++'
        'libx11'
        'qt5-base'
        'qt5-x11extras')
    
    DESTDIR="$pkgdir" cmake --install build-qt5
    install -D -m644 QHotkey/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
