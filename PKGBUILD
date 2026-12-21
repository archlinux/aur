# Maintainer: taotieren <admin@taotieren.com>

pkgname=fantascene-dynamic-wallpaper-git
pkgver=2.1.6.r23.g85cf83c
pkgrel=1
pkgdesc=" dynamic wallpaper. A very nice animated wallpaper on X11 systems.Support Movie and Web animated wallpaper."
arch=($CARCH)
url="https://github.com/dependon/fantascene-dynamic-wallpaper"
license=('GPL-3.0-only')
provides=(${pkgname})
conflicts=(${pkgname} ${pkgname%-git})
_qt=qt6
depends=(
    glib2
    libstdc++.so
    libglvnd
    libx11
    libxcb
    libxext
    xcb-util-wm
    mpv
    ${_qt}-charts
    ${_qt}-base
    ${_qt}-multimedia
    ${_qt}-webengine
)
makedepends=(
    git
    ${_qt}-tools
    pkgconf
    make
)
source=("${pkgname%-git}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${pkgname%-git}"
    git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    git -C "${srcdir}/${pkgname%-git}" clean -dfx

    cd "${srcdir}/${pkgname%-git}"

    # Fix: Qt 6.12 不再通过 QFileIconProvider 间接提供 QFileInfo 完整定义
    # iconprovider.cpp 调用了 info.filePath()，需要显式包含 QFileInfo
    sed -i '/#include <QImageReader>/a #include <QFileInfo>' \
        src/desktop/iconprovider.cpp
}

build() {
    cd "${srcdir}/${pkgname%-git}"
    export CXXFLAGS="${CXXFLAGS} -fpermissive"
    qmake6 ./${pkgname%-git}.pro -spec linux-g++ CONFIG+=qtquickcompiler -o build/
    make -C ./build
}

package() {
    cd "${srcdir}/${pkgname%-git}"
    make INSTALL_ROOT="${pkgdir}" -C ./build install
}
