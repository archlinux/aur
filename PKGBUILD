# Maintainer: ponleou <dev dot ponleousk at gmail dot com>

pkgname=pyroclast
pkgver=0.7.1
pkgrel=1
epoch=1
pkgdesc="Runs large AI models on one AMD Radeon card, with a page in your browser. Written from scratch in Rust and HIP, with an OpenAI-compatible server. RDNA 3; RDNA 2 and 4 experimental. Windows and Linux."
arch=('x86_64')
url="https://github.com/AlienTekOrigin/Pyroclast"
license=('MIT')
depends=('rocm-hip-sdk' 'python' 'python-pillow' 'curl')
makedepends=('rust' 'rocm-hip-sdk')
optdepends=('python-pillow-heif: HEIC picture decoder support'
            'xdg-utils: open web UI in browser')
conflicts=('pyroclast-bin' 'pyroclast-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/AlienTekOrigin/Pyroclast/archive/refs/tags/v$pkgver.tar.gz"
        bench-dir.patch
        habit-dir.patch
        main-engine-dir.patch
        pins-dir.patch
        pyroclast-resolve-symlink.patch
        start-tool-dir.patch
        ui-dir.patch)
sha256sums=('4d316644282069348d6a90978ffa2eb7a19685c74bc58bb66fb7ef5889a8df0f'
            'eacad53468c176efee48ad9bd3140d1b93973eb52e6c8d5e5d77562952a6308f'
            '29f5576c1bd004cd77bca08bb6fef5ec314ee81bfca7d62337c35fe8d8a00c8b'
            '4500174d3838613fd6d675451b19c81a4505bafd7adfaa30b8a5574f909a698e'
            '594640a0455868584e14d1a45df9618f13ceda9ab569828ad3db841ba492deff'
            'c0e0813f1094b2f56ed231f91bb77123e92e3e9a2ab5edaab697423ff4a33f54'
            '6d7607dc832fa9efb609be63c001e42af1234968b3d9502c3d087734e9a6884d'
            'b9d5605dbbebb16388ed37b15f20b3a41735d59c83d0617138a71c066b9a4e4e')
install=$pkgname.install

prepare() {
    cd "${pkgname^}-$pkgver"
    patch -Np1 -i ../bench-dir.patch
    patch -Np1 -i ../habit-dir.patch
    patch -Np1 -i ../main-engine-dir.patch
    patch -Np1 -i ../pins-dir.patch
    patch -Np1 -i ../pyroclast-resolve-symlink.patch
    patch -Np1 -i ../start-tool-dir.patch
    patch -Np1 -i ../ui-dir.patch
}

build() {
    cd "${pkgname^}-$pkgver"
    cargo build --release
}

package() {
    cd "${pkgname^}-$pkgver"
    install -dm755 "$pkgdir/opt/$pkgname"

    # the engine
    install -Dm755 "target/release/pyroclast" "$pkgdir/opt/$pkgname/target/release/pyroclast"

    # symlink binary because tool scripts expect the engine to be there
    install -dm755 "$pkgdir/opt/$pkgname/target/release"
    ln -sf "target/release/pyroclast" "$pkgdir/opt/$pkgname/$pkgname-engine"

    # the start script and tools
    install -Dm755 "pyroclast.sh" "$pkgdir/opt/$pkgname/pyroclast.sh"
    install -dm755 "$pkgdir/opt/$pkgname/tools"
    install -Dm644 "tools/bench.py" "$pkgdir/opt/$pkgname/tools/"
    install -Dm644 "tools/server_test.py" "$pkgdir/opt/$pkgname/tools/"
    install -Dm644 "tools/start.py" "$pkgdir/opt/$pkgname/tools/"

    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -dm755 "$pkgdir/usr/bin"
    ln -sf "/opt/$pkgname/pyroclast.sh" "$pkgdir/usr/bin/$pkgname"
    ln -sf "/opt/$pkgname/$pkgname-engine" "$pkgdir/usr/bin/$pkgname-engine"
}
