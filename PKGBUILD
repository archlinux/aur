# Maintainer: ponleou <dev dot ponleousk at gmail dot com>

pkgname=pyroclast
pkgver=0.5.12
pkgrel=1
pkgdesc="From-scratch Rust/HIP inference engine for NemoChonk Nano 95B on RDNA 3 and RDNA 4 Radeons (tested on RX 7900 XTX): page-locked experts, CPU/GPU split, draft guessing, OpenAI-compatible server. With measured benchmarks."
arch=('x86_64')
url="https://github.com/AlienTekOrigin/Pyroclast"
license=('custom:Pyroclast-noncommercial-license')
depends=('rocm-hip-sdk' 'python' 'python-pillow' 'python-psutil')
makedepends=('rust' 'rocm-hip-sdk')
optdepends=('python-pillow-heif: HEIC picture decoder support')
conflicts=('pyroclast-bin' 'pyroclast-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/AlienTekOrigin/Pyroclast/archive/refs/tags/v$pkgver.tar.gz"
        bench-dir.patch
        main-engine-dir.patch
        monitor-tool-dir.patch
        pyroclast-resolve-symlink.patch
        start-tool-dir.patch)
sha256sums=('ce05e2e9709b6a9e922332ce362b795cd4abbd2b3def93fafa445abd4c4229e3'
            '8367d275fe47986a326bb0c204483731be7d0f5102793143adabe4055449e2cb'
            'ada5892c7f1a068e30a0c98f98f862d9e19d27822e58e1bf6c68ee1ea31aee93'
            '40b2d2e240ab894a984b49c37127af6d5d30da3e18189a8409b75ab1e18e59b2'
            'b1d9ff14cd8ffd2fa5f949eb8848b29636a8e59faf205b49e06c42915ce7b2bc'
            'e3d120d8c747010fad05f45bf5bde927d943a1c04996f17127f6ff42a62edf79')
install=$pkgname.install

prepare() {
    cd "${pkgname^}-$pkgver"
    patch -Np1 -i ../bench-dir.patch
    patch -Np1 -i ../main-engine-dir.patch
    patch -Np1 -i ../monitor-tool-dir.patch
    patch -Np1 -i ../pyroclast-resolve-symlink.patch
    patch -Np1 -i ../start-tool-dir.patch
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
    install -Dm644 "tools/monitor.py" "$pkgdir/opt/$pkgname/tools/"
    install -Dm644 "tools/server_test.py" "$pkgdir/opt/$pkgname/tools/"
    install -Dm644 "tools/start.py" "$pkgdir/opt/$pkgname/tools/"

    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -dm755 "$pkgdir/usr/bin"
    ln -sf "/opt/$pkgname/pyroclast.sh" "$pkgdir/usr/bin/$pkgname"
    ln -sf "/opt/$pkgname/$pkgname-engine" "$pkgdir/usr/bin/$pkgname-engine"
}
