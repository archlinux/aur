# Maintainer: wolfyrion <7496388+wolfyrion@users.noreply.github.com>
# Wolf CE built from the release's tagged source. For the ready-built
# package, see wolf-ce-bin. Made from packaging/aur in the Wolf CE source by
# tools/aur-update.sh.
pkgname=wolf-ce
pkgver=2.2.17
pkgrel=1
pkgdesc="Memory scanner, debugger and trainer for Linux, Wine, Proton and Steam games; opens Cheat Engine tables"
arch=('x86_64')
url="https://github.com/wolfyrion/Wolf-CE"
license=('MIT')
depends=('qt6-base' 'capstone' 'elfutils' 'openssl' 'zlib' 'hicolor-icon-theme' 'libcap')
optdepends=('soundtouch: pitch-corrected audio under the speedhack'
            'mono: Mono/Unity dissector for native Mono games'
            'sqlite: the SQL objects of Lua scripts (createSQLite3Connection)'
            'qt6-wayland: native Wayland windows')
makedepends=('git' 'cmake' 'ninja' 'qt6-tools' 'python' 'jdk-openjdk')
provides=('wolfce')
conflicts=('wolfce' 'wolf-ce-bin')
install=wolf-ce.install
options=('!debug')
# WOLFCE_SOURCE: another copy of the repository (with the tag), for a test.
source=("$pkgname::git+${WOLFCE_SOURCE:-https://github.com/wolfyrion/Wolf-CE.git}#tag=v$pkgver"
        'wolf-ce-ptrace' 'wolf-ce-ptrace-save.hook' 'wolf-ce-ptrace-restore.hook')
sha256sums=('SKIP'
            'd020b3af2d9e20612a62f7fa4d137cd8e81df8d62e913a4659de9cc90f7291de' 'f6718491a1e72b6aadd54591cf3f563a513c646bc48c4f604e63a4c034274323' '2152f5fd8d7789cac4153fddad4ae077f3931fa61f911360fa51469fb176c6f5')

build() {
    # Keystone is not in the Arch repositories: CMake fetches its pinned
    # 0.9.2 release during the build.
    cmake -S "$pkgname" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=lib
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$pkgname/packaging/wolf-ce.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/wolfce.svg"
    for size in 16 24 32 48 64 256 512; do
        install -Dm644 "$pkgname/packaging/icons/wolf-ce-$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/wolfce.png"
    done
    # An update keeps the ptrace capability the user gave the programs.
    install -Dm755 wolf-ce-ptrace "$pkgdir/usr/share/libalpm/scripts/wolf-ce-ptrace"
    install -Dm644 -t "$pkgdir/usr/share/libalpm/hooks" wolf-ce-ptrace-save.hook wolf-ce-ptrace-restore.hook
}
