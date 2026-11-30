# Maintainer: PureFallen <archlinux.snoring858@passmail.net>
# Contributor: Nogweii <packages@nogweii.net>

pkgname=poptracker
pkgver=0.36.0
pkgrel=1
pkgdesc='universal, scriptable randomizer tracking solution that is open source, runs everywhere and supports auto-tracking.'
arch=(x86_64)
# keep pkgname in upstream URL all lowercase as otherwise build path will break
url="https://github.com/black-sliver/poptracker"
license=(GPL-3.0-only)
depends=(sdl2 sdl2_image sdl2_ttf openssl)
makedepends=(git meson)
source=("git+${url}.git#tag=v${pkgver}"
	poptracker.desktop
        openssl4-fix.patch)
sha256sums=('bc9a42cd81d15c2d0799cf4a5b0d74b8edc76e70b3fb8311646c852a0e17b18f'
            '6d84910cabcadf7c14bc74fc4c1fc6e3402ee8bbcce07d6e7b4609ea456fd8e7'
            'ce873a5b5490ef728b58c27f157399e245a5d34f9207c03648d63e7c13dab475')

prepare() {
    cd "$pkgname"
    git submodule update --init --recursive
    patch -Np1 -i "${srcdir}/openssl4-fix.patch"
}

build() {
    cd "$pkgname"
    meson setup build && meson compile -C build
}

package() {
    cd "$pkgname"
    install -Dm755 -t "$pkgdir/usr/share/$pkgname" "build/$pkgname"
    mkdir -p "$pkgdir/usr/bin"
    cat << EOF > "$pkgdir/usr/bin/$pkgname"
#!/bin/sh
cd /usr/share/$pkgname
exec ./$pkgname "\$@"
EOF
    chmod 755 "$pkgdir/usr/bin/$pkgname"

    # install assets to /usr/share/poptracker
    install -d "$pkgdir/usr/share/$pkgname"
    cp -r assets "$pkgdir/usr/share/$pkgname"

    install -Dm644 -t "$pkgdir/usr/share/applications" ../poptracker.desktop
}
