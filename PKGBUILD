# Maintainer: ponleou <dev dot ponleousk at gmail dot com>

pkgname=pyroclast
pkgver=0.6.25
pkgrel=1
pkgdesc="Runs large AI models on one AMD Radeon card, with a page in your browser. Written from scratch in Rust and HIP, with an OpenAI-compatible server. RDNA 3; RDNA 2 and 4 experimental. Windows and Linux."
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
        pins-dir.patch
        pyroclast-resolve-symlink.patch
        start-tool-dir.patch
        ui-dir.patch)
sha256sums=('5fb539f769ab870902f21847ee3b519c0932a0a919dbdf6b7c1bb8ab5ad7ff8f'
            '8367d275fe47986a326bb0c204483731be7d0f5102793143adabe4055449e2cb'
            '27ddd0e2dd93774bbbe80869196162e8a1341a9129552b1d5e22765b02849fa2'
            '4149cf8d3a582aa96514870aaa7777e6981cce5d18a5393b46ba9c26847980c9'
            '54e09057fbf95506539f487318cf8107d2968b8d05e55b1ad384923c3ebba4ce'
            '67b254a21b9b49c3a6be418eecd080823b98f8f937d60eb31df7233a4e596ad6'
            '3ac6e4ab0fb6bebf176012b9652e46677c9a25d47663b982f2a915629d4453c1')
install=$pkgname.install

prepare() {
    cd "${pkgname^}-$pkgver"
    patch -Np1 -i ../bench-dir.patch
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
