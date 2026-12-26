# Maintainer: Emiliopg91

_pkgname=strength-coach-for-garmin
pkgname=${_pkgname}-git
pkgver=7.3.3.r1.g0078a9b
pkgrel=1
pkgdesc='Sync your devices and track your strength training (development version)'
arch=('x86_64')
url="https://github.com/Emiliopg91/${_pkgname}"
license=('GPL-3.0-or-later')

source=("${_pkgname}::git+${url}.git#branch=main")
sha256sums=('SKIP')

depends=('libnotify' 'sudo' 'webkit2gtk-4.1' 'xdg-utils' 'zlib-ng-compat')
optdepends=(
  'claude-code: AI coach through Claude Code'
  'openai-codex>=0.180: AI coach through Codex'
  'github-copilot-cli: AI coach through GitHub Copilot'
)
makedepends=('clang' 'git' 'just' 'llvm' 'mold' 'npm' 'pnpm' 'python-toml' 'python-yaml' 'rust>=1:1.100' 'sccache')

provides=("${_pkgname}")
conflicts=("${_pkgname}" 'garmin-tracker-rs' 'strength-tracker-rs')

pkgver() {
  cd "$srcdir/${_pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/${_pkgname}"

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
  cd "$srcdir/${_pkgname}/src-tauri/target/release/bundle/deb"
  # The bundle is named after the version in Cargo.toml, not pkgver
  cp -a Strength\ Coach\ for\ Garmin_*_*/data/* "${pkgdir}"
}
