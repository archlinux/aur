# Maintainer: Tim van Leuverden <TvanLeuverden at Gmail dot com>

pkgname=ruri
pkgver=2.1.2
pkgrel=1
pkgdesc="Calculates the CRC-32 of a file and checks it against the filename"
arch=('x86_64' 'i686' 'armv7h' 'aarch64')
url="https://gitlab.com/Timmy1e/ruri"
license=('AGPL-3.0-or-later')

depends=('glibc' 'libgcc')

makedepends=('cargo')

source=(
  "https://gitlab.com/Timmy1e/ruri/-/archive/v${pkgver}/ruri-v${pkgver}.tar.gz"
)

sha256sums=(
  '422cbd0600322d9aa55b80a8171579ca30695f8877109b9259a450744e3a7195'
)

prepare() {
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cd "${srcdir}/${pkgname}-v${pkgver}"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cd "${srcdir}/${pkgname}-v${pkgver}"
  cargo build --frozen --release --all-features --bins
}

check() {
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cd "${srcdir}/${pkgname}-v${pkgver}"
  cargo test --frozen --all-features
}

package() {
  cd "${srcdir}/${pkgname}-v${pkgver}"
  install -Dm755 "target/release/${pkgname}" -t "${pkgdir}/usr/bin/"

  local manpage
  manpage=$(find target/release/build -type f -name ruri.1 \
              -printf '%T@\t%p\n' | sort -n | tail -n1 | cut -f2)
  if [[ -z ${manpage} ]]; then
    echo "Generated man page ruri.1 not found under target/release/build" >&2
    return 1
  fi
  install -Dm644 "${manpage}" -t "${pkgdir}/usr/share/man/man1/"
}

# vim: sw=2 ts=2 tw=80 et:
