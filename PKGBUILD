# Maintainer: LIghtJUNction <https://github.com/LIghtJUNction>
pkgname=ztty
pkgver=0.7.0
pkgrel=1
pkgdesc='Lightweight assembly terminal emulator for X11 and Wayland'
arch=('x86_64')
url='https://github.com/LIghtJUNction/ztty'
license=('MIT')
depends=('ncurses' 'ttf-dejavu')
checkdepends=('python')
options=('!strip' '!debug')
_commit=bbd2140bf670710344e0997c6e4b36cd64307636
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz"
        'https://github.com/asmrsh/imagecodecs/releases/download/v0.1.0/imagecodecs-0.1.0.tar.gz'
        'https://github.com/asmrsh/compound-text/releases/download/v0.1.0/compound-text-0.1.0.tar.gz'
        'https://github.com/asmrsh/xkb-lite/releases/download/v0.1.0/xkb-lite-0.1.0.tar.gz')
noextract=('imagecodecs-0.1.0.tar.gz' 'compound-text-0.1.0.tar.gz' 'xkb-lite-0.1.0.tar.gz')
sha256sums=('8c2bdd716c62732bda63732050a4ba69bc3671693e315e73999803e89f4615a5'
            '49c86b4026b8ebc99fab505c8c38ff371b2263401fe7fe022fab0546d64cd862'
            '4ec35f752c6ac2b08e4ba176ac824c93aebbfd4c6e0d498b83ed5f11517ea90c'
            '474af320bb096c4ef7e1f2b0c56601428c3f2e38228fe8047f5888a8fd41aa55')

prepare() {
    cd "$pkgname-$_commit"
    mkdir -p .asmr/lib
    tar -xf "$srcdir/imagecodecs-0.1.0.tar.gz" -C .asmr lib/libimagecodecs.a
    tar -xf "$srcdir/compound-text-0.1.0.tar.gz" -C .asmr lib/libcompound-text.a
    tar -xf "$srcdir/xkb-lite-0.1.0.tar.gz" -C .asmr lib/libxkb-lite.a
}

build() {
    cd "$pkgname-$_commit"
    sh scripts/build.sh --release
}

check() {
    cd "$pkgname-$_commit"
    test "$(build/ztty --version)" = "$pkgname $pkgver"
    python tools/test_asm.py --binary build/ztty
}

package() {
    cd "$pkgname-$_commit"
    install -Dm755 build/ztty "$pkgdir/usr/bin/ztty"
    install -Dm644 assets/ztty.desktop "$pkgdir/usr/share/applications/ztty.desktop"
    sed -i 's|^Exec=.*|Exec=/usr/bin/ztty|' "$pkgdir/usr/share/applications/ztty.desktop"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
