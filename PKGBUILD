# Maintainer: soloturn <soloturn@gmail.com>
# Co-Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=cosmic-comp-git
pkgver=1.12.0.r58.gc907151
pkgrel=1
pkgdesc="Compositor for the COSMIC desktop environment"
arch=('x86_64' 'aarch64')
url="https://github.com/pop-os/cosmic-comp"
license=('GPL-3.0-only')
depends=(
  'fontconfig'
  'libdisplay-info'
  'libseat.so'
  'libinput'
  'libxcb'
  'libxkbcommon'
  'mesa'
  'pixman'
  'systemd'
  'wayland'
)
makedepends=(
  'cargo'
  'git'
  'just'
  'mold'
)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=('git+https://github.com/pop-os/cosmic-comp.git'
        'switch_to_libdisplay-info-rs_0.4.0_fork.patch')
sha256sums=('SKIP'
            'a28a063fae2fe83afbaaa1681a35e2b583657824e2f1736d04be16c0d1d7986e')

pkgver() {
  cd "${pkgname%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^epoch-//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname%-git}"

  # Patch to switch to a libdisplay-info-rs fork with support for libdisplay 0.4.0
  # See https://github.com/Smithay/libdisplay-info-rs/issues/19#issuecomment-7752252866
  # and https://github.com/pop-os/cosmic-comp/pull/3230
  patch -Np1 -i ../switch_to_libdisplay-info-rs_0.4.0_fork.patch

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple

  # Use thin LTO
  sed 's/lto = "fat"/lto = "thin"/' -i Cargo.toml
}

build() {
  cd "${pkgname%-git}"
  export RUSTUP_TOOLCHAIN=stable

  # use mold instead of lld to speed up build
  RUSTFLAGS+=" -C link-arg=-fuse-ld=mold"

  # use nice to build with lower priority
  nice just build-release --frozen
}

package() {
  cd "${pkgname%-git}"
  just rootdir="$pkgdir" install
}
