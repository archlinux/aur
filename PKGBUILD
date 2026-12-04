# Maintainer: bash000000 <m2588953@outlook.com>

pkgname=tsrs
# Upstream version is 7.1.0-beta.tsrs9. pkgver cannot contain '-', so the
# TypeScript prerelease suffix uses '_' and the source keeps the real tag.
_tsver=7.1.0-beta
_tsrev=tsrs9
pkgver=7.1.0_beta.tsrs9
pkgrel=1
_srcname="${pkgname}-${_tsver}.${_tsrev}"
pkgdesc='TypeScript compiler and language server written in Rust'
arch=(x86_64 aarch64)
url='https://github.com/oxc-project/tsrs'
license=(Apache-2.0)
depends=(glibc gcc-libs)
makedepends=(rust)
source=("${_srcname}.tar.gz::${url}/archive/refs/tags/v${_tsver}.${_tsrev}.tar.gz")
sha256sums=('866c4e2a0f87a2406c1d8880ea472c05e00c3663455f2a8b909fdaf899af95ff')
# profile.release already uses fat LTO; do not add makepkg's C LTO on top.
options=(!lto)

# rust-toolchain.toml pins 1.100.1. RUSTUP_TOOLCHAIN overrides it so rustup uses
# the toolchain selected by the environment (or the distro's stable) instead of
# downloading the pinned one.
export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"

prepare() {
  cd "$_srcname"
  export TSRS_TS_VERSION="$_tsver"
  cargo fetch --locked
}

build() {
  cd "$_srcname"
  export TSRS_TS_VERSION="$_tsver"
  # Standalone build: the default (embedded) feature includes lib.*.d.ts in the
  # binary. Do not add tsrs_cli/noembed; that is for the npm platform packages,
  # which read the libraries beside the executable.
  cargo build --release --locked -p tsrs_cli
}

package() {
  cd "$_srcname"
  install -Dm755 target/release/tsrs "$pkgdir/usr/bin/tsrs"

  # The npm package's tsrs-lint is a launcher that inserts --lint; provide the
  # same entry point for Oxlint's type-aware backend.
  cat > "$pkgdir/usr/bin/tsrs-lint" <<'EOF'
#!/bin/sh
exec tsrs --lint "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/tsrs-lint"

  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
