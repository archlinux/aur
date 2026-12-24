pkgname=caesium-image-compressor-git
pkgver=1.5.0.r2.g8b18716
pkgrel=1
pkgdesc="High-performance image compressor CLI written in Rust"
arch=('x86_64')
url="https://github.com/Lymphatus/caesium-clt"
license=('Apache')
makedepends=('git' 'rust' 'cargo')
provides=('caesiumclt')
conflicts=('caesiumclt')
source=("git+https://github.com/Lymphatus/caesium-clt.git")
sha256sums=('SKIP')

pkgver() {
    cd caesium-clt
    git describe --long --tags --always | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd caesium-clt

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
    cd caesium-clt

    # Install binary
    install -Dm755 target/release/caesiumclt "$pkgdir/usr/bin/caesiumclt"

    # Install license
    if [[ -f LICENSE.md ]]; then
        install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    fi
}
