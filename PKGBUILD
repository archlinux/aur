# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=halloy-git
_pkgname="${pkgname%-git}"
pkgver=2026.10.r276.g7fc23f8
pkgrel=1
pkgdesc='An open-source IRC client written in Rust, with the Iced GUI library'
arch=(x86_64 aarch64)
url='https://github.com/squidowl/halloy'
license=('GPL-3.0-or-later')
depends=(
  hicolor-icon-theme
  openssl
  alsa-lib # libasound.so.2
  glibc    # libc.so.6, libm.so.6
  libgcc   # libgcc_s.so.1
  libxcb   # libxcb.so.1
  sqlite   # libsqlite3.so.0
  xz       # liblzma.so.5
  zstd     # libzstd.so.1
)
makedepends=(git cargo)
checkdepends=(cargo)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=(!lto)
source=("git+${url}")
sha256sums=('SKIP')

prepare() {
  cd "${_pkgname}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target $(rustc --print host-tuple)
}

pkgver() {
  cd "${_pkgname}"

  git describe --long --tags --exclude nightly --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
  cd "${_pkgname}"

  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  export ZSTD_SYS_USE_PKG_CONFIG=1
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --locked --profile packaging --all-features
}

check() {
  cd "${_pkgname}"

  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  export ZSTD_SYS_USE_PKG_CONFIG=1
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --locked --profile packaging --all-features
}

package() {
  cd "${_pkgname}"

  install -Dm755 "target/packaging/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
  install -Dm644 "assets/linux/org.squidowl.${_pkgname}.appdata.xml" -t "${pkgdir}/usr/share/appdata/metainfo"
  install -Dm644 "assets/linux/org.squidowl.${_pkgname}.desktop" -t "${pkgdir}/usr/share/applications"

  cp -r assets/linux/icons "${pkgdir}/usr/share/"
}
