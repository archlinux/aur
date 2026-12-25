# Maintainer: Maxr1998 <aur@maxr1998.de>

: ${FVM_CACHE_PATH:=$SRCDEST/fvm-cache}
export FVM_CACHE_PATH

pkgname=finamp
pkgver=1.1.0
pkgrel=1
pkgdesc="An open source Jellyfin music player"
arch=("x86_64" "aarch64")
url="https://github.com/finamp-app/finamp"
license=('MPL-2.0')
depends=('gtk3' 'pango' 'libmpv.so')
makedepends=('git' 'clang' 'cmake' 'fvm' 'ninja' 'patchelf' 'xz')
source=("$pkgname-$pkgver.tar.gz::$url/archive/${pkgver//_/-}.tar.gz")
b2sums=('3bb1d40a658594dfbbc9497154dbaf98a73f0f88aef8e8bd9b374fc4d0303ddb7b3919ad9bc9884d7294f87a3aec2f9f58df6f93d3f97a6364c05344ff6152d4')

prepare() {
    cd "$pkgname-${pkgver//_/-}"
    fvm install --skip-pub-get
    fvm flutter --suppress-analytics pub get
}

build() {
    cd "$pkgname-${pkgver//_/-}"
    fvm flutter --suppress-analytics build linux --release --no-pub
}

package() {
    cd "$pkgname-${pkgver//_/-}/build/linux/x64/release/bundle"
    install -dm755 "$pkgdir/opt/$pkgname"
    cp -rdp --no-preserve=ownership . "$pkgdir/opt/$pkgname/"

    # Fix RUNPATHs
    patchelf --set-rpath '$ORIGIN' "$pkgdir/opt/$pkgname/lib"/*.so

    cd "$srcdir/$pkgname-${pkgver//_/-}"
    # Install desktop entry
    install -dm755 "$pkgdir/usr/share/applications/"
    m4 -D__INSTALL_PATH__="/opt/$pkgname" "assets/finamp.desktop.m4" > "$pkgdir/usr/share/applications/$pkgname.desktop"

    # Install icons
    install -dm755 "$pkgdir/usr/share/icons/hicolor"
    cp -rdp --no-preserve=ownership "assets/icon/linux/." "$pkgdir/usr/share/icons/hicolor"

    install -Dm644 "README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 "LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
