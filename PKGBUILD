# Maintainer: BurekOne <zaludjenik at hotmail dot com>

pkgname=mission-thunderbolt-linux
_app=mission-thunderbolt
pkgver=2.0g
pkgrel=1
pkgdesc="Launcher for the classic Mac OS sci-fi roguelike Mission: THUNDERBOLT (bring your own copy), using a patched Executor 2000"
arch=('x86_64')
url="https://en.wikipedia.org/wiki/Mission_Thunderbolt"
# Launcher scripts: MIT.  Bundled Executor 2000 build: MIT, plus the GPL-2.0+
# cxmon debugger it links.  The game itself is NOT included.
license=('MIT' 'GPL-2.0-or-later')
depends=('sdl2' 'boost-libs' 'readline' 'ncurses' 'python' 'hicolor-icon-theme')
makedepends=('git' 'cmake' 'boost' 'ruby' 'perl')
conflicts=('mission-thunderbolt')
optdepends=('kdialog: folder picker on first run (KDE)'
            'zenity: folder picker on first run (GNOME and others)')
options=('!lto' '!debug')

# Executor 2000 (https://github.com/autc04/executor) and its submodules,
# pinned to the revisions this package was tested with.
_executor=9b40476bdfb99de27f0682ca3e2393d8230136b9
source=("executor::git+https://github.com/autc04/executor.git#commit=$_executor"
        "syn68k::git+https://github.com/autc04/syn68k.git#commit=1dd14ff23f73995441c5e1037def14158bfb0487"
        "PowerCore::git+https://github.com/autc04/PowerCore.git#commit=e3ac568aff6cae1378b06b1664746f2f3b53eebd"
        "cxmon::git+https://github.com/autc04/cxmon.git#commit=3592a52778ae4cd3230af34712addb3c5f1c38a6"
        "lmdb::git+https://github.com/LMDB/lmdb.git#commit=c279e0477c713076893e8c2b1a6337e421c15867"
        "lmdbxx::git+https://github.com/autc04/lmdbxx.git#commit=af9f90b7adc8ae4c19b7c8b3727af8b5b20b50f1"
        "cmrc::git+https://github.com/vector-of-bool/cmrc.git#commit=952ffddba731fc110bd50409e8d2b8a06abbd237"
        "multiversal::git+https://github.com/autc04/multiversal.git#commit=6f4b1203374880e4ca13b5007d0751689fdd67bf"
        "googletest::git+https://github.com/google/googletest.git#commit=a1cc8c55195661a58ad60c3bb062a0b9c302710d"
        "executor-sdl2-sound-scaling.patch"
        "mission-thunderbolt"
        "mission-thunderbolt.desktop"
        "mt-prepare.py"
        "macres.py"
        "LICENSE")
sha256sums=('52eaffaf3b1f3a69d729a554e210f3740d15258f4fad16411cd28215167a26b5'
            'ae832ccd8d6f49b6c807fce8f30bf7801fdc5e2ae09c4d7a750939057a06d73d'
            'e1815b6c2136b21b56e55c89612f66468162f5fc989d38cc291e534cd8f5fed6'
            '1c9c3f602fda71633fa0a47f02c4d9785541c03d49779d9b460edc7ee5d425fe'
            'd24bdf3b1eff2f740d121dbd90f40be4a7829f7dc1b669c110e2bb47a7bced87'
            'def90429f426454097245c4fde6ef019550ca3de29dfd9f630d5493115c843b6'
            '7c85be08e9e1dbabe0cd276f287d1285640b4e54c56b58c109cc6d6535068be3'
            'a77d27a97d47b7477276d10c01660b898f87e95a602f90d39ca3a572e23274f2'
            'a5fe10817b0e07cfcc5b2ed13750c38fb558b7a8d11cffa79e0194285a620465'
            'b00f7ddb6f451d4b8acdc9cce742416a5fe82d24121bda126222b38a521d2ed6'
            '26800a245314916a0c487d7fdaf67c030ab44ec80bb8e9c289f4c624c18fe8ec'
            '0bf03ed3f0c516c0b0d99ad27594c794aae1c63c250b3a2eaeb24d2b3927bc30'
            '16214e9e24b199e13e250ed43865b0cdf5d7f04018afcad8c2b1f8aa4854e864'
            'ad148e2e9b575197f763823ee23c9a6e7593f7778d0ab129a6e70f319686aa13'
            'd7f76ea79c4f1331c323250b089159531bac9279ebf3d6d4ac21e729fec7bd1a')

prepare() {
    cd executor
    git submodule init
    local m
    for m in syn68k PowerCore cxmon lmdb lmdbxx cmrc multiversal; do
        git config "submodule.$m.url" "$srcdir/$m"
    done
    git config submodule.tests/googletest.url "$srcdir/googletest"
    git -c protocol.file.allow=always submodule update

    # SDL2 front end: real sound, silent-buffer fix, volume, sharp scaling,
    # window title/app id, F11 fullscreen, clean shutdown; fixes the
    # inverted --nosound switch.
    patch -Np1 -i "$srcdir/executor-sdl2-sound-scaling.patch"
}

build() {
    cmake -B build -S executor \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
        -DFRONT_ENDS=sdl2 \
        -Wno-dev
    cmake --build build --target executor-sdl2
}

package() {
    # With a single front end the binary is simply called "executor".
    install -Dm755 build/executor "$pkgdir/usr/lib/$_app/executor-sdl2"
    install -Dm644 mt-prepare.py macres.py -t "$pkgdir/usr/lib/$_app/"
    install -Dm755 $_app "$pkgdir/usr/bin/$_app"
    install -Dm644 $_app.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 executor/COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING.executor"
}
