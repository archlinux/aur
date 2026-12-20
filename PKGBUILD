# Maintainer: Samuel Wanjare <wanjare@magpiny.dev>
pkgname=sysinfoviewer
pkgver=1.2.0
pkgrel=1
pkgdesc="SysMon — Clean, fast Linux system monitor with interactive visual disk usage analysis"
arch=('x86_64')
url="https://github.com/Magpiny/sysmon"
license=('MIT')
provides=('sysmon')
conflicts=('sysmon')
depends=('wxwidgets-gtk3' 'curl' 'alsa-lib' 'libdrm' 'pciutils' 'upower' 'util-linux')
makedepends=('cmake' 'gcc' 'git' 'pkgconf' 'boost')
options=('!debug')
source=("sysmon::git+https://github.com/Magpiny/sysmon.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
    cd "$srcdir/sysmon"
    cmake -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DSYSMON_BUILD_TESTS=OFF
    cmake --build build -j"$(nproc)"
}

package() {
    cd "$srcdir/sysmon"
    DESTDIR="$pkgdir" cmake --install build
}
