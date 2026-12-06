# Maintainer: bash000000 <m2588953@outlook.com>

pkgname=tsrs
# Upstream package version is 7.1.0-rc.1 (it bundles TypeScript 7.1.1-rc).
# pkgver cannot contain '-', so the tag's hyphen becomes '_' while the source
# URL keeps the real tag. _tsver is the TypeScript version stamped into the
# binary and npm metadata.
_upver=7.1.0-rc.1
_tsver=7.1.1-rc
pkgver=7.1.0_rc.1
pkgrel=1
_srcname="${pkgname}-${_upver}"
pkgdesc='TypeScript compiler and language server written in Rust, with the Node.js API'
arch=(x86_64 aarch64)
url='https://github.com/oxc-project/tsrs'
license=(Apache-2.0)
depends=(nodejs glibc gcc-libs)
makedepends=(rust pnpm)
optdepends=('oxlint: type-aware linting through tsrs-lint')
source=("${_srcname}.tar.gz::${url}/archive/refs/tags/v${_upver}.tar.gz")
sha256sums=('dc3b33ce8390e2ef0a5bf2f47ce587c732c8aa886c0debe1148082b862d1c63c')
# profile.release already uses fat LTO; do not add makepkg's C LTO on top.
options=(!lto)

# rust-toolchain.toml pins 1.100.1. RUSTUP_TOOLCHAIN overrides it so rustup uses
# the toolchain selected by the environment (or the distro's stable) instead of
# downloading the pinned one.
export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"

_triple() {
  case "$CARCH" in
    x86_64) echo x86_64-unknown-linux-gnu ;;
    aarch64) echo aarch64-unknown-linux-gnu ;;
    *) echo "unsupported CARCH: $CARCH" >&2; return 1 ;;
  esac
}

_platform() {
  case "$CARCH" in
    x86_64) echo linux-x64-gnu ;;
    aarch64) echo linux-arm64-gnu ;;
    *) echo "unsupported CARCH: $CARCH" >&2; return 1 ;;
  esac
}

prepare() {
  cd "$_srcname"
  cargo fetch --locked

  # Only the JS API build tooling in npm/ (tsc and @types/node); do not pull the
  # playground workspace's dependencies.
  cd npm
  pnpm install --ignore-workspace --lockfile=false --ignore-scripts
}

build() {
  cd "$_srcname"
  export TSRS_TS_VERSION="$_tsver"

  # npm layout: the binary reads lib.*.d.ts from its own directory, and the
  # platform package ships them beside it.
  cargo build --release --locked -p tsrs_cli --features tsrs_cli/noembed

  node npm/build.mjs \
    --binary "$(_triple)=target/release/tsrs" \
    --out "$srcdir/npm-dist"
}

package() {
  cd "$_srcname"

  # Keep the platform package inside the main package: Node resolves
  # @tsrs/<platform> through tsrs/node_modules, so the whole install lives
  # under /usr/lib/node_modules/tsrs.
  install -d "$pkgdir/usr/lib/node_modules"
  cp -a "$srcdir/npm-dist/tsrs" "$pkgdir/usr/lib/node_modules/tsrs"
  install -d "$pkgdir/usr/lib/node_modules/tsrs/node_modules/@tsrs"
  cp -a "$srcdir/npm-dist/tsrs-$(_platform)" \
    "$pkgdir/usr/lib/node_modules/tsrs/node_modules/@tsrs/$(_platform)"

  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/node_modules/tsrs/bin/tsrs "$pkgdir/usr/bin/tsrs"
  ln -s /usr/lib/node_modules/tsrs/bin/tsrs-lint "$pkgdir/usr/bin/tsrs-lint"

  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
