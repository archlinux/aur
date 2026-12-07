# Maintainer: azzbcc (https://aur.archlinux.org/account/azzbcc)
pkgname=fcitx5-sogou-caret-fix
pkgver=0.2.0
pkgrel=5
pkgdesc='Keep the Sogou candidate panel on screen and near the caret on KDE Wayland'
arch=('x86_64')
url='https://aur.archlinux.org/packages/fcitx5-sogou-caret-fix'
license=('GPL-2.0-or-later')
depends=('fcitx5-sogou' 'plasma-workspace' 'kwin' 'xorg-xwayland' 'systemd' 'python'
         'glibc' 'gcc-libs' 'libx11' 'libxrandr' 'qt6-base' 'qt6-declarative'
         'kconfig' 'kwindowsystem' 'libglvnd')
makedepends=('cmake' 'pkgconf')
options=('!debug')
source=('CMakeLists.txt' 'position.c' 'caretprobe.cpp' 'qmldir' 'monitor.qml'
        'kwin-anchor.py' 'build-manifest.py' 'cpis-candidate-position.service' 'README.md' 'LICENSE')

build() {
    cmake -S "$srcdir" -B "$srcdir/build" -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None
    cmake --build "$srcdir/build"
    python "$srcdir/build-manifest.py" "$srcdir/build/abi.json"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"
    local units="$pkgdir/usr/lib/systemd/user"
    local payload="$pkgdir/usr/lib/$pkgname"
    install -m644 -t "$payload" "$srcdir/kwin-anchor.py" "$srcdir/monitor.qml"
    install -m644 -t "$payload/probe" "$srcdir/qmldir"
    install -Dm644 "$srcdir/cpis-candidate-position.service" "$units/cpis-candidate-position.service"
    install -d "$units/plasma-workspace-wayland.target.wants"
    ln -s ../cpis-candidate-position.service \
        "$units/plasma-workspace-wayland.target.wants/cpis-candidate-position.service"
    install -Dm644 "$srcdir/build/abi.json" "$pkgdir/usr/lib/$pkgname/abi.json"
    install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('f8dffa88206e393c903c26e422bf46d6541f7a5d3af10b2e69d4214036abdcc3'
            'e147c08215ab5559eb732c43bfd26b26f336716f3bdd647b10faecd948db58f5'
            '76163f2d14074a4f4cbcc2bb6a142cabe929d0f17180b34fb10a206c6e72139c'
            '978d2846eff4019a38175315625fd136cfabc6fa154b47965da32e3186a04795'
            '91777b5d7d979952f4a6c9671c9a7d943f1603a64993c94dc5fb2b5db0d26799'
            'c306f499b834060ae8dec404979c48101bcac7717a002d41cf004baabfe8642d'
            '5896797293c3633d62c9bdd14219282b32c417202d2b0b404f24d6a3e262c2d2'
            'e250c95cf48d8289474b1d8bb218f1c44819bb9380715dfa53668f624c47da7a'
            '8f00d4c58c350bcdc68649588624faeff45d5c3ea9bb9750edb4bc2ce5194e6d'
            'aaf135472f81c5b4a0dca9367e5bb5e9750032b5bebe5442b36e4c0a47430df3')
