# Maintainer: eckso <eckso@eckso.io>

pkgname=knobs
pkgver=1.0.1
pkgrel=1
pkgdesc='View or change system performance settings.'
arch=(x86_64)
url=https://codeberg.org/junip0r/knobs
license=(AGPL3)
provides=(knobs)
makedepends=(cargo clang cmake git)
conflicts=(knobs)
source=("$pkgname::git+https://codeberg.org/junip0r/knobs")
sha1sums=(SKIP)

_knobs_commit=f0fe68a30dd33a94444dbe45afb72a6a5558ecab
_ryzenadj_commit=44438e1ba2bd5882b7ce68b6d2cfae9599fcf2b8

# FIXME when using gcc, the linker doesn't receive a -L for the dir containing libryzenadj.a
export CC=clang

# optimizations don't improve performance for knobs, they just make the binary huge
export RUSTFLAGS=$(echo $RUSTFLAGS | sed -E 's/-C opt-level=[^ ]+//g')

_profile=release
check_option lto y && _profile=release-lto

_cargoflags="--profile=$_profile -F ryzen"

prepare_knobs() {
  cd "$pkgname"
  git submodule update --init
  git checkout $_knobs_commit
}

prepare_ryzenadj() {
  cd "$pkgname/crate/ryzenadj/libryzenadj-sys/RyzenAdj"
  git checkout $_ryzenadj_commit
}

prepare() {
  (prepare_knobs;)
  (prepare_ryzenadj;)
}

build() {
  cd $pkgname
  if command -v rustup > /dev/null 2>&1; then
    rustup run stable cargo build $_cargoflags
  else
    cargo build $_cargoflags
  fi
}

package() {
  install -Dm755 "$pkgname/target/$_profile/knobs" "$pkgdir/usr/bin/knobs"
  install -Dm644 "$pkgname/LICENSE" "$pkgdir/usr/share/doc/${pkgname}/LICENSE"
  install -Dm644 "$pkgname/README.md" "$pkgdir/usr/share/doc/${pkgname}/README.md"
}
