# Maintainer: Nguyen Phi <nguyenphidt at gmail dot com>
#
# Kept in https://github.com/ngosen/ibus-ngosen/tree/main/packaging/aur; its release workflow
# pushes it here. Send changes there.

pkgname=ibus-ngosen-git
pkgver=1.12.0.1.r1.g51ac7e7
pkgrel=1
pkgdesc="Ngó Sen, a Vietnamese input method for IBus (development version)"
arch=('x86_64')
url="https://github.com/ngosen/ibus-ngosen"
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT' 'CC-BY-SA-4.0' 'ODC-By-1.0' 'CC0-1.0')
depends=('ibus' 'python' 'python-gobject' 'gtk4' 'libadwaita' 'hicolor-icon-theme'
         'glibc' 'gcc-libs' 'libxcb' 'wayland')
makedepends=('git' 'cmake' 'ninja' 'rust')
provides=("ibus-ngosen=$pkgver")
# fcitx5-ngosen installs the forward-keys extension of the same name.
conflicts=('ibus-ngosen' 'fcitx5-ngosen')
options=('!debug')
# next is where features are tried before a release; the core is the commit its submodule names.
source=("git+$url.git#branch=next"
        "git+https://github.com/ngosen/ngosen.git")
sha256sums=('SKIP'
            'SKIP')

prepare() {
    cd ibus-ngosen
    git submodule init
    git config submodule.ngosen.url "$srcdir/ngosen"
    git -c protocol.file.allow=always submodule update
}

pkgver() {
    git -C ibus-ngosen describe --long --tags --match 'ibus-ngosen-*' |
        sed 's/^ibus-ngosen-//; s/-\([0-9]*\)-g/.r\1.g/; s/-/./'
}

build() {
    # makepkg keeps the folder of an earlier version, which may use another generator.
    rm -rf build
    cmake -S ibus-ngosen -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBEXECDIR=lib/ibus \
        -DNGOSEN_IBUS_TESTS=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    # bamboo-core, built into the engine, is the MIT part.
    install -Dm644 "ibus-ngosen/ngosen/bamboo-rs/vendor/bamboo-core/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE.bamboo-core"
    # The tables of Đoán dấu, counted in Wikipedia and FineWeb-2.
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" "ibus-ngosen/ngosen/LICENSES/CC-BY-SA-4.0.txt" \
        "ibus-ngosen/ngosen/LICENSES/ODC-By-1.0.txt"
}
