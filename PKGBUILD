# Maintainer: agony <27015 at riseup dot net>

pkgname=bazel-diff-git
pkgver=r769.e27d771
pkgrel=1
pkgdesc='Determine impacted Bazel targets between two revisions (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/Tinder/bazel-diff'
license=('BSD-3-Clause')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git' 'protobuf')
optdepends=('bazel: generate target hashes of a workspace'
            'git: partial graph hashing and the serve command')
provides=('bazel-diff')
conflicts=('bazel-diff')
options=('!lto')
source=("bazel-diff::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd bazel-diff
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd bazel-diff
  _version="$(git describe --tags | sed 's/^v//')"
  sed -i "/^name = \"bazel-diff\"$/{n;s/^version = .*/version = \"${_version}\"/}" Cargo.toml Cargo.lock
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd bazel-diff
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export PROTOC=/usr/bin/protoc
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/"
  cargo build --frozen --release
}

check() {
  cd bazel-diff
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export PROTOC=/usr/bin/protoc
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/"
  cargo test --frozen --release --lib --bins
}

package() {
  cd bazel-diff
  install -Dm755 target/release/bazel-diff -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
