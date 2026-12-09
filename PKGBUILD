# Maintainer:  kernel1024 <kernelonline at gmail dot com>

# Arch Linux VCS package for nlbwmon
pkgname=nlbwmon-git
pkgver=r46.29236be
pkgrel=1
pkgdesc='Conntrack-based per-host network traffic accounting'
arch=('x86_64' 'aarch64')
url='https://github.com/jow-/nlbwmon'
license=('ISC')
depends=('glibc' 'libubox' 'libnl' 'zlib' 'systemd' 'kmod' 'coreutils' 'grep')
makedepends=('git' 'cmake')
provides=('nlbwmon')
conflicts=('nlbwmon')
backup=('etc/nlbwmon.conf')
source=('nlbwmon::git+https://github.com/jow-/nlbwmon.git'
        'nlbwmon.service'
        'nlbwmon.conf'
        'nlbwmon-modules.conf'
        'nlbwmon-sysctl.conf'
        'cmake4compat.patch')
sha256sums=('SKIP'
            'fa4515e58588ae06e21ae79bf47fcf56d37158057c0bb6e5b14ef94f1bb89d2c'
            'd9201b2b86b39f056fd7e72e3133d92bf342b4e138fe033201d4cf069cd451d0'
            '31b966cbdc4be22ad000f348444074f443a25f2370b1e43475313a25dafb5462'
            'a0af63c2a3eae6202e0894d17c25c0e6e900d84dbbed8fdcd801e107a55b2180'
            '8c9744c5a6445780c55f260ec73c3174fe10714499fa33f689c0f8065ca16ade')

pkgver() {
    cd "$srcdir/nlbwmon"
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$srcdir/nlbwmon"
    # Keep compiler diagnostics, but do not turn newer compiler warnings into
    # build failures. Let Arch's makepkg compiler flags control optimization.
#    sed -i '/^[[:space:]]*add_definitions(/s/ -Werror\b//g; /^[[:space:]]*add_definitions(/s/ -Os\b//g; /^[[:space:]]*add_definitions(/s/ -g3\b//g; /^[[:space:]]*add_definitions(/s/(-Os /(/' CMakeLists.txt
    sed -i '/^[[:space:]]*add_definitions(/s/ -Os\b//g; /^[[:space:]]*add_definitions(/s/ -g3\b//g; /^[[:space:]]*add_definitions(/s/(-Os /(/' CMakeLists.txt
    patch -N -i ../cmake4compat.patch
}

build() {
    cmake -S "$srcdir/nlbwmon" -B "$srcdir/build" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DLIBNL_LIBRARY_TINY=OFF
    cmake --build "$srcdir/build"
}

package() {
    # Upstream CMake installs into sbin; Arch uses /usr/bin.
    install -Dm755 "$srcdir/build/nlbwmon" "$pkgdir/usr/bin/nlbwmon"
    # Upstream selects client mode based on argv[0].
    ln -s nlbwmon "$pkgdir/usr/bin/nlbw"
    install -Dm644 "$srcdir/nlbwmon/protocols.txt" "$pkgdir/usr/share/nlbwmon/protocols"
    install -Dm644 "$srcdir/nlbwmon/COPYING" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
    install -Dm644 "$srcdir/nlbwmon/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$srcdir/nlbwmon.service" "$pkgdir/usr/lib/systemd/system/nlbwmon.service"
    install -Dm644 "$srcdir/nlbwmon.conf" "$pkgdir/etc/nlbwmon.conf"
    install -Dm644 "$srcdir/nlbwmon-modules.conf" "$pkgdir/usr/lib/modules-load.d/nlbwmon.conf"
    install -Dm644 "$srcdir/nlbwmon-sysctl.conf" "$pkgdir/usr/lib/sysctl.d/60-nlbwmon.conf"
}
