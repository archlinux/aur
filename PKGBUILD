# Maintainer: agony <27015 at riseup dot net>

pkgname=bazel-diff
pkgver=85.0.0
pkgrel=1
pkgdesc='Determine impacted Bazel targets between two revisions'
arch=('x86_64' 'aarch64')
url='https://github.com/Tinder/bazel-diff'
license=('BSD-3-Clause')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'protobuf')
checkdepends=('git')
optdepends=('bazel: generate target hashes of a workspace'
            'git: partial graph hashing and the serve command')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4b7c8f5300be3ffa2d8715a1cc2eef77642435146b780be0a48b77257dce8bc1')

prepare() {
  cd "${pkgname}-${pkgver}"
  sed -i "/^name = \"bazel-diff\"$/{n;s/^version = .*/version = \"${pkgver}\"/}" Cargo.toml Cargo.lock
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export PROTOC=/usr/bin/protoc
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/"
  cargo build --frozen --release
}

check() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export PROTOC=/usr/bin/protoc
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/"
  cargo test --frozen --release --lib --bins
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/bazel-diff -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
