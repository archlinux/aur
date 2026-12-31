# Maintainer: Nocifer <apmichalopoulos at gmail dot com>

pkgname=kcast
pkgver=0.5.2
pkgrel=1
pkgdesc='A KDE Plasma 6 widget that lets you cast video files or YouTube URLs to Chromecast devices in your local network'
arch=('x86_64')
url='https://github.com/Agundur-KDE/KCast'
license=('GPL-3.0-only')
depends=('avahi' 'catt' 'plasma-integration')
makedepends=('extra-cmake-modules' 'vulkan-headers')
source=("https://github.com/Agundur-KDE/KCast/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('36cb28723ca0881e420a46d62d81d48dc844d0ce0dc56c3cf4d7d449fa65494bc76ed7a04a201154366e6f425e80ba0e8b82b8901f6fed9957550a87b7e392de')

build() {
    cd KCast-"${pkgver}"

    cmake -B build -DCMAKE_BUILD_TYPE='Release'

    make -C build
}

package() {
    cd KCast-"${pkgver}"/build

    make DESTDIR="${pkgdir}" install
}
