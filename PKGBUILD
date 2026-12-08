pkgname=strength-coach-for-garmin
pkgver=5.8.2
pkgrel=1
pkgdesc='Sync your devices and track your strength training'
arch=('x86_64')
url="https://github.com/Emiliopg91/${pkgname}"
license=('GPL-3.0-or-later')

source=(
  "git+$url.git#tag=$pkgver"
)
sha256sums=(
  'SKIP'
)

depends=('libnotify' 'sudo' 'webkit2gtk-4.1' 'xdg-utils' 'zlib-ng-compat')
makedepends=('clang' 'lld' 'mold' 'npm' 'pnpm' 'python-toml' 'python-yaml' 'rust>=1:1.100' 'sccache')

conflicts=('garmin-tracker-rs' 'strength-tracker-rs')
replaces=('garmin-tracker-rs' 'strength-tracker-rs')

install=${pkgname}.install

build() {
  cd "$srcdir/${pkgname}"

  export RUSTC_WRAPPER=sccache
  export CARGO_BUILD_JOBS=$(nproc)

  if [ -z "$GITHUB_ACTIONS" ] && [ -z "$CI" ]; then
    export RUSTFLAGS="-C target-cpu=native"
  else
    export RUSTFLAGS=""
  fi

  # Profile of the tests, committed by `make publish` when it has cargo-pgo, if this rustc reads it
  export RUSTFLAGS="$RUSTFLAGS $(resources/packaging/pgo_flags.sh)"

  # Cross-language LTO when clang and lld match rustc's LLVM. It links with lld, so without
  # `make build`, whose `mold --run` would take over the linker
  source resources/packaging/cross_lto.sh
  if [ "$XLTO" = 1 ]; then
    pnpm tauri build
  else
    export RUSTFLAGS="$RUSTFLAGS -C link-arg=-fuse-ld=mold"
    make build
  fi
}

package() {
  cd "$srcdir/${pkgname}/src-tauri/target/release/bundle/deb"
  cp -a Strength\ Coach\ for\ Garmin_${pkgver}_*/data/* "${pkgdir}"

  cd "$srcdir/${pkgname}/resources/linux"
  install -Dm555 strength-coach-for-garmin-launcher.sh "$pkgdir/usr/share/strength-coach-for-garmin/strength-coach-for-garmin-launcher.sh"
}