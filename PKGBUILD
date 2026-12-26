# Maintainer: ponleou <dev dot ponleousk at gmail dot com>

pkgname=pyroclast
pkgver=0.6.1
pkgrel=1
pkgdesc="From-scratch Rust/HIP inference engine for NemoChonk Nano 95B on RDNA 3 and RDNA 4 Radeons (tested on RX 7900 XTX): page-locked experts, CPU/GPU split, draft guessing, OpenAI-compatible server. With measured benchmarks."
arch=('x86_64')
url="https://github.com/AlienTekOrigin/Pyroclast"
license=('custom:Pyroclast-noncommercial-license')
depends=('rocm-hip-sdk' 'python' 'python-pillow' 'curl')
makedepends=('rust' 'rocm-hip-sdk')
optdepends=('python-pillow-heif: HEIC picture decoder support'
            'xdg-utils: open web UI in browser')
conflicts=('pyroclast-bin' 'pyroclast-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/AlienTekOrigin/Pyroclast/archive/refs/tags/v$pkgver.tar.gz"
        bench-dir.patch
        main-engine-dir.patch
        pyroclast-resolve-symlink.patch
        start-tool-dir.patch
        ui-dir.patch)
sha256sums=('ca4e50d4dfe66679919a3b697d0f8e766d77b725419eb9fa5574865047fdca4e'
            '8367d275fe47986a326bb0c204483731be7d0f5102793143adabe4055449e2cb'
            '2f00f6fb0b2ccfbcb00f2ed8b33483de669e93dc2a30250774454d7ac8517e13'
            '54e09057fbf95506539f487318cf8107d2968b8d05e55b1ad384923c3ebba4ce'
            '8e9589073daa6bb0a0f33a6f84036c0aaf1009a3342304a3e58d3943145eb964'
            '4cced8e367f65525e6377bc90375e1c0d63c06699440de33510313901b833b39')
install=$pkgname.install

prepare() {
    cd "${pkgname^}-$pkgver"
    patch -Np1 -i ../bench-dir.patch
    patch -Np1 -i ../main-engine-dir.patch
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
