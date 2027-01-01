# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=dzdl
pkgver=0.4.0
pkgrel=1
pkgdesc='Download music from Deezer, from the command line or right from the website'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/crabvk/dzdl'
# Besides dzdl itself (MIT), the binary contains TagLib (MPL-1.1),
# the Mozilla CA certificate list (MPL-2.0) and Unicode data (Unicode-3.0).
license=('MIT AND MPL-1.1 AND MPL-2.0 AND Unicode-3.0')
depends=('glibc')
makedepends=('zig>=0.17.1')
source=("$url/-/archive/$pkgver/$pkgname-$pkgver.tar.gz")
b2sums=('a971466f735d854c0cfd2bf718ccfc5514e12cd09bce00209af66caa5016d3e2f4c5a9f8b5e9e7a4025846cd7c083bf62d7609478496dfd055f9af9cf5353380')

prepare() {
    cd "$pkgname-$pkgver"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
    # Dependencies are pinned by hash in build.zig.zon.
    zig build --fetch=all
}

build() {
    cd "$pkgname-$pkgver"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
    DESTDIR="build" zig build \
        --summary all \
        --prefix /usr \
        --build-id=sha1 \
        -Doptimize=ReleaseFast \
        -Dtarget="$CARCH-linux-gnu" \
        -Dcpu=baseline
}

check() {
    cd "$pkgname-$pkgver"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
    zig build test \
        --summary all \
        -Dtarget="$CARCH-linux-gnu" \
        -Dcpu=baseline
}

package() {
    cd "$pkgname-$pkgver"
    cp -a build/* "$pkgdir"
    install -Dm644 service/dzdl@.service -t "$pkgdir/usr/lib/systemd/system"
    install -Dm644 service/dzdl -t "$pkgdir/usr/lib/dinit.d"
    install -dm755 "$pkgdir/usr/share/$pkgname"
    cp -r extension "$pkgdir/usr/share/$pkgname/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 vendor/blowfish/LICENSE "$pkgdir/usr/share/licenses/$pkgname/blowfish-LICENSE"
    # Statically linked Zig dependencies.
    for dep in clap known_folders toml unicoder zg; do
        install -Dm644 zig-pkg/$dep-*/LICENSE "$pkgdir/usr/share/licenses/$pkgname/$dep-LICENSE"
    done
    install -Dm644 zig-pkg/zg-*/unicode_license/license.txt \
        "$pkgdir/usr/share/licenses/$pkgname/Unicode-3.0.txt"
    install -Dm644 README.md config.example.toml -t "$pkgdir/usr/share/doc/$pkgname"
}
