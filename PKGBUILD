pkgname=vanity-cuda
pkgver=0.1.0
pkgrel=1
pkgdesc="CUDA-accelerated vanity public key generator for WireGuard"
arch=('x86_64')
url="https://github.com/inflation/vanity-cuda"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'nvidia-utils')
makedepends=('cargo' 'cuda' 'git')
# Commit of the v0.1.0 tag, pinned so a moved tag cannot change the source.
_commit=5c249635fa7f9048531f242acd347e578bc3412b
source=("git+$url.git#commit=$_commit")
sha256sums=('SKIP')

_env() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # Normally set by /etc/profile.d/cuda.sh, which needs a new login after installing cuda.
    export CUDA_PATH="${CUDA_PATH:-/opt/cuda}"
    export NVCC_CCBIN="${NVCC_CCBIN:-/usr/bin/g++}"
}

prepare() {
    cd "$pkgname"
    _env
    cargo fetch --locked
}

build() {
    cd "$pkgname"
    _env
    cargo build --frozen --release
}

check() {
    cd "$pkgname"
    _env
    # The tests run the kernel on the GPU and compare it with curve25519-dalek.
    if [[ ! -e /dev/nvidiactl ]]; then
        echo "WARNING: no NVIDIA GPU visible, tests skipped" >&2
        return 0
    fi
    cargo test --frozen --release
}

package() {
    cd "$pkgname"
    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE THIRD-PARTY-NOTICES
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md ALGORITHM.md
}
