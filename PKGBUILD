# Maintainer: kekmacska

pkgname=tinyasr-git
pkgver=39021c5
pkgrel=1
pkgdesc="Lightweight speech recognition library and collection of quantized INT4 models bringing competitive, multilingual ASR accuracy at a tiny download size"
arch=('x86_64' 'aarch64')
url="https://huggingface.co/TelegramMessenger/TinyASR"
license=('GPL-3.0')
makedepends=('cargo' 'git' 'clang')
provides=(${pkgname%-*})
source=("git+https://github.com/dkaraush/tinyasr.git")
b2sums=('SKIP')

pkgver() {
    cd "$srcdir/${pkgname%-*}"
    git describe --tags --long --always | sed -E 's/^v//; s/([^-]*-g)/r\1/; s/-/./g'
}

prepare() {
    cd "$srcdir/${pkgname%-*}"
    sed -i 's/"rlib", "staticlib"/"cdylib"/' Cargo.toml
}

build() {
    cd "$srcdir/${pkgname%-*}"
    cargo update
    export CC=clang
    export CXX=clang++
    export AR=llvm-ar
    export RANLIB=llvm-ranlib
    export RUSTFLAGS="\
        -C opt-level=3 \
        -C target-cpu=native \
        -C embed-bitcode=yes \
        -C codegen-units=1 \
        -C strip=symbols \
        -C relocation-model=pic \
        -C link-arg=-fuse-ld=lld \
        -C link-arg=-Wl,--icf=safe \
        -C link-arg=-Wl,--gc-sections \
        -C link-arg=-Wl,--as-needed \
        -C link-arg=-Wl,-O3 \
        -C link-arg=-fno-plt \
        -C link-arg=-Wl,-z,relro \
        -C link-arg=-Wl,-z,now \
        -C link-arg=-Wl,-z,noexecstack \
        -C link-arg=-Wl,-z,separate-code \
    "

    cargo build --release
}

package() {
    cd "$srcdir/${pkgname%-*}"

    install -Dm755 "target/release/lib${pkgname%-*}.so" "$pkgdir/usr/lib/lib${pkgname%-*}.so"

    install -Dm644 include/*.h -t "$pkgdir/usr/include/${pkgname%-*}"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname%-*}/LICENSE"
}
