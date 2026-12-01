# Maintainer: Karlach-xd <zarieltiefling at protonmail dot com>
# Contributor: éclairevoyant
# Contributor: Anthony Wang <ta180m at pm dot me>
# Contributor: Chris Lane <aur at chrislane dot com>

_pkgname=digikam
pkgname="$_pkgname-git"
pkgver=9.2.0.r66.6ac14bf0a2
pkgrel=1
pkgdesc='An advanced digital photo management application'
arch=('x86_64')
license=('GPL-2.0-or-later')
url='https://www.digikam.org/'
depends=(
    exiv2
    expat
    ffmpeg
    glib2
    glibc
    imagemagick
    jasper
    kcompletion
    kconfig
    kconfigwidgets
    kcoreaddons
    kfilemetadata
    ki18n
    kiconthemes
    kio
    knotifications
    knotifyconfig
    kservice
    kwidgetsaddons
    kwallet
    kxmlgui
    lcms2
    lensfun
    libgcc
    libglvnd
    libgomp
    libgphoto2
    libheif
    libjpeg-turbo
    libjxl
    libksane
    libpng
    libstdc++
    libtiff
    libx11
    libxml2
    libxslt
    opencv
    perl
    perl-image-exiftool
    qt6-base
    qt6-multimedia
    qt6-networkauth
    qt6-scxml
    qt6-svg
    qt6-webengine
    sh
    solid
    sonnet
    threadweaver
    x265
    zlib
)
makedepends=(
    boost
    doxygen
    eigen
    extra-cmake-modules
    git
    kdoctools
)
optdepends=('darktable: RAW import'
            'hugin: panorama tool'
            'qt6-imageformats: support for additional image formats (WEBP, TIFF)'
            'rawtherapee: RAW import'
            'kcalendarcore: for Calendar tool to setup ical special events (install before building)'
            'ccache: greatly speeds up future re-builds (install before building)')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+https://invent.kde.org/graphics/$_pkgname.git"
        disable-aesthetic-detector.patch)
sha256sums=('SKIP'
            '2424fc4a3ce5f6c6a821f24696487aa8ece97f27c5fe9f8a0b1fc6f61c07281f')

pkgver() {
    git -C $_pkgname describe --long --tags | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g'
}

prepare() {
    # Allow OpenCV 5.x (upstream caps at 4.99.0, see bug #522887)
    sed -i '/^set(OPENCV_MAX_VERSION/s/"4\.99\.0"/"5.99.0"/' $_pkgname/core/CMakeLists.txt

    # TensorFlow models are not supported on OpenCV 5.1
    # https://gitlab.archlinux.org/archlinux/packaging/packages/digikam/-/blob/main/disable-aesthetic-detector.patch
    patch -d $_pkgname -p1 < ../disable-aesthetic-detector.patch
}

build() {
    cmake -B build -S $_pkgname \
        -DCMAKE_BUILD_TYPE=None \
        -DBUILD_TESTING=OFF \
        -DENABLE_KFILEMETADATASUPPORT=ON \
        -DENABLE_MEDIAPLAYER=ON \
        -DENABLE_AKONADICONTACTSUPPORT=OFF \
        -DENABLE_APPSTYLES=ON \
        -DENABLE_NLSEARCH_LLAMACPP=OFF \
        -DBUILD_WITH_CCACHE=ON \
        -Wno-author
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}

