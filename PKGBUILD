# Maintainer: Hartmut Seichter <hartmut@technotecture.com>
# based on vrpn-git: David Runge <dave@sleepmap.de>

pkgname=vrpn
pkgver=7.40
pkgrel=1

_pkg=${pkgname}
_pkg_tag=${pkgver/./_}

pkgdesc='Virtual Reality Peripheral Network library and tools'
arch=('x86_64')
url="https://vrpn.github.io/"
license=('Boost')
depends=('gpm' 'hidapi' 'libusb')
provides=("vrpn")
conflicts=("vrpn-git")
makedepends=('cmake')

# starting from 07.40 use the release
source=("${pkgname}-${pkgver}.zip::https://github.com/vrpn/vrpn/releases/download/version_0${pkgver}/vrpn_0${_pkg_tag}.zip")

# checksum assigned manual
sha256sums=('60d1d10bddedd651626b6432b88fdb492f8dbdf0734890444d94ad35972f137b')

build(){

    local cmake_options=(
        -B build
        -S $pkgname
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
        -D CMAKE_POLICY_VERSION_MINIMUM=3.12
        -D CMAKE_INSTALL_PREFIX='/usr'
        -D BUILD_TESTING=OFF
        -D VRPN_BUILD_CLIENTS=ON
        -D VRPN_BUILD_CLIENT_LIBRARY=ON
        -D VRPN_BUILD_EXTRA_COMPILER_WARNINGS=ON
        -D VRPN_BUILD_HID_GUI=OFF
        -D VRPN_BUILD_JAVA=OFF
        -D VRPN_BUILD_PROFILING_SUPPORT=OFF
        -D VRPN_BUILD_PYTHON=OFF
        -D VRPN_BUILD_PYTHON_HANDCODED_2X=OFF
        -D VRPN_BUILD_PYTHON_HANDCODED_3X=OFF
        -D VRPN_BUILD_SERVERS=ON
        -D VRPN_BUILD_SERVER_LIBRARY=ON
        -D VRPN_BUILD_TEST_RPC_GENERATION=OFF
        -D VRPN_GPL_SERVER=ON
        -D VRPN_HIDAPI_USE_LIBUSB=ON
        -D VRPN_HID_DEBUGGING=OFF
        -D VRPN_INCLUDE_INTERSENSE=OFF
        -D VRPN_INCLUDE_PHASESPACE=OFF
        -D VRPN_USE_DEV_INPUT=ON
        -D VRPN_USE_FREESPACE=OFF
        -D VRPN_USE_GHOST=OFF
        -D VRPN_USE_GPM_MOUSE=OFF
        -D VRPN_USE_HDAPI=OFF
        -D VRPN_USE_HID=ON
        -D VRPN_USE_JOYLIN=ON
        -D VRPN_USE_JSONNET=OFF
        -D VRPN_USE_LIBNIFALCON=OFF
        -D VRPN_USE_LIBUSB_1_0=ON
        -D VRPN_USE_LOCAL_HIDAPI=OFF
        -D VRPN_USE_LOCAL_JSONCPP=OFF
        -D VRPN_USE_MICROSCRIBE=OFF
        -D VRPN_USE_MOTIONNODE=OFF
        -D VRPN_USE_MPI=OFF
        -D VRPN_USE_NATIONAL_INSTRUMENTS=OFF
        -D VRPN_USE_NATIONAL_INSTRUMENTS_MX=OFF
        -D VRPN_USE_NIDAQ=OFF
        -D VRPN_USE_PHANTOM_SERVER=OFF
        -D VRPN_USE_TRIVISIOCOLIBRI=OFF
        -D VRPN_USE_USDIGITAL=OFF
        -D VRPN_USE_VIEWPOINT=OFF
        -D VRPN_USE_WIIUSE=OFF
    )

    cmake "${cmake_options[@]}"
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
