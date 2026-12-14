# Maintainer: azzbcc (https://aur.archlinux.org/account/azzbcc)
pkgname=fcitx5-sogou-caret-fix
pkgver=0.3.0
pkgrel=1
pkgdesc='Keep the Sogou candidate panel on screen and near the caret on KDE Wayland'
arch=('x86_64')
url='https://aur.archlinux.org/packages/fcitx5-sogou-caret-fix'
license=('GPL-2.0-or-later')
depends=('fcitx5-sogou' 'plasma-workspace' 'kwin' 'xorg-xwayland' 'systemd' 'python'
         'glibc' 'gcc-libs' 'libx11' 'libxrandr' 'qt6-base' 'qt6-declarative'
         'kconfig' 'kwindowsystem' 'libglvnd' 'dbus' 'fcitx5')
makedepends=('cmake')
optdepends=('cmake: configure automatic caret plugin rebuilds'
            'gcc: compile the caret plugin automatically after library upgrades'
            'make: run automatic caret plugin builds'
            'pkgconf: resolve build dependencies during automatic rebuilds')
options=('!debug')
source=('CMakeLists.txt' 'position.c' 'caretprobe.cpp' 'qmldir' 'monitor.qml'
        'kwin-anchor.py' 'build-manifest.py' 'cpis-candidate-position.service'
        'cpis-caret-rebuild.py' 'cpis-caret-smoke.py' 'cpis-caret-rebuild.service' 'cpis-caret-prebuild.service'
        'cpis-caret-prebuild.conf' '95-cpis-caret-prebuild.hook' 'README.md' 'LICENSE')

build() {
    cmake -S "$srcdir" -B "$srcdir/build" -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None
    cmake --build "$srcdir/build"
    python "$srcdir/build-manifest.py" "$srcdir/build/abi.json"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"
    local units="$pkgdir/usr/lib/systemd/user"
    local payload="$pkgdir/usr/lib/$pkgname"
    install -m644 -t "$payload" "$srcdir/"{kwin-anchor.py,monitor.qml,cpis-caret-rebuild.py,cpis-caret-smoke.py}
    install -m644 -t "$payload/probe" "$srcdir/qmldir"
    install -d "$payload/src"
    install -m644 -t "$payload/src" "$srcdir/"{CMakeLists.txt,position.c,caretprobe.cpp,build-manifest.py,kwin-anchor.py,monitor.qml,qmldir}
    install -d "$units"
    install -m644 -t "$units" "$srcdir/cpis-candidate-position.service" "$srcdir/cpis-caret-rebuild.service"
    install -Dm644 "$srcdir/cpis-caret-prebuild.service" "$pkgdir/usr/lib/systemd/system/cpis-caret-prebuild.service"
    install -Dm644 "$srcdir/cpis-caret-prebuild.conf" "$pkgdir/usr/lib/sysusers.d/cpis-caret-prebuild.conf"
    install -Dm644 "$srcdir/95-cpis-caret-prebuild.hook" "$pkgdir/usr/share/libalpm/hooks/95-cpis-caret-prebuild.hook"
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
            '288a5addde9bb0fdc36d2671a99d8d70a6cb1a1b045e03349415dc3c370037b2'
            'c3b5c15485b7255882c799884b61de72bc3639dca851bb8bae7ce4e6ad8e4a47'
            'b71a0f9a5c2e422f63ef94982e3d15c0fd00f8c2fc93c508075a2e305b363a20'
            '9c537e47298630b64ede97aaf19a19cd3f302acfbc1e594694b34a67f74f2703'
            '2d5ceacc084e6f2c2321a81b87807d069c051427fcfada13c74b924d32c7ca60'
            '272ab69182b819e454d1de43b757efe0835352dcffbcdd32ddf4e927110cb574'
            '77bccb6d7a7e16213bd2a0a6b569bde785ccad74d87df8d79f814197091380c5'
            '0a8feb5d1c3d0d9bc9e056d6276fb81d7fe3579f0abe8787e591efb7b4938b0e'
            'ca5e45752cb70a3e3345850992cc8cd01a0c7e340622e310c1459b402db2976b'
            'c2711bbf093755c98ceab7310876846d752607af145e5c256fe28a7dd283e9c2'
            'aaf135472f81c5b4a0dca9367e5bb5e9750032b5bebe5442b36e4c0a47430df3')
