pkgname=strength-coach-for-garmin
pkgver=7.3.3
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
optdepends=(
  'claude-code: AI coach through Claude Code'
  'openai-codex>=0.180: AI coach through Codex'
  'github-copilot-cli: AI coach through GitHub Copilot'
)
makedepends=('clang' 'just' 'llvm' 'mold' 'npm' 'pnpm' 'python-toml' 'python-yaml' 'rust>=1:1.100' 'sccache')

conflicts=("${pkgname}-git" 'garmin-tracker-rs' 'strength-tracker-rs')
replaces=('garmin-tracker-rs' 'strength-tracker-rs')

install=${pkgname}.install

build() {
  cd "$srcdir/${pkgname}"

  export RUSTC_WRAPPER=sccache
  export CARGO_BUILD_JOBS=$(nproc)

  if [ -z "$GITHUB_ACTIONS" ] && [ -z "$CI" ]; then
    export RUSTFLAGS="-C target-cpu=native -C link-arg=-fuse-ld=mold"
  else
    export RUSTFLAGS="-C link-arg=-fuse-ld=mold"
  fi

  # PGO profile committed by `just publish`, if this rustc reads it
  export RUSTFLAGS="$RUSTFLAGS $(resources/packaging/pgo_flags.sh)"

  just build
}

package() {
  cd "$srcdir/${pkgname}/src-tauri/target/release/bundle/deb"
  cp -a Strength\ Coach\ for\ Garmin_${pkgver}_*/data/* "${pkgdir}"
}