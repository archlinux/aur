# Maintainer: ponleou <dev dot ponleousk at gmail dot com>

pkgname=pyroclast
pkgver=0.7.7
pkgrel=1
epoch=1
pkgdesc="Runs large AI models on one AMD Radeon card, with a page in your browser. Written from scratch in Rust and HIP, with an OpenAI-compatible server. RDNA 3; RDNA 2 and 4 experimental. Windows and Linux."
arch=('x86_64')
url="https://github.com/AlienTekOrigin/Pyroclast"
license=('MIT')
depends=('rocm-hip-sdk' 'python' 'python-pillow' 'curl')
makedepends=('rust' 'rocm-llvm' 'rocm-device-libs')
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
sha256sums=('89162b5064969576f5c2ad6a146fa22debd5b3e59caab5dd778821e9dbcc7181'
            'eacad53468c176efee48ad9bd3140d1b93973eb52e6c8d5e5d77562952a6308f'
            '943245faf539ae2d266b9312bba24d8123ccf6c038a80b0e919927230578bb2e'
            '6f336fb6895decafe28729d1f37a269ce9042ab820b2b705468399533a1409ed'
            'c0e0813f1094b2f56ed231f91bb77123e92e3e9a2ab5edaab697423ff4a33f54'
            '013993bf0c3541742fdcd5f6dba3d5ac41de495828f37546b9602c70299653f1'
            'a319ccd4407c2edd7d81e8453aa5edd6b454f0df153fe4446c14ac5b495fb743')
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
