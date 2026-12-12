# Maintainer: Cláudio "Patola" Sampaio <https://github.com/Patola>

pkgname=vrturner-git
_pkgname=vrturner
pkgver=0.1.3.r0.g7814247
pkgrel=1
pkgdesc="Smooth or snap turning on the right stick for any PC VR game, on SteamVR and WiVRn"
arch=('x86_64')
url="https://github.com/Patola/vrturner"
license=('GPL-3.0-or-later')
# openxr: the OpenXR loader, loaded at run time (so namcap doesn't see it).
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'openvr' 'openxr' 'qt6-base'
         'qt6-declarative')
makedepends=('cargo' 'git')
optdepends=('steam: for the SteamVR backend (SteamVR is installed through Steam)'
            'wivrn-server: for the WiVRn backend')
provides=("$_pkgname")
conflicts=("$_pkgname")
# The C++ parts (OpenVR layer, CXX-Qt) end up in static archives linked by
# rustc; GCC's LTO objects in those don't link reliably.
options=('!lto')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

# 0.1.0.rN.gHASH: N commits after release 0.1.0 (r-count.hash before any tag).
pkgver() {
  cd "$_pkgname"
  ( set -o pipefail
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/vrturner "$pkgdir/usr/bin/vrturner"
  # SteamVR action manifest and default controller bindings
  install -Dm644 resources/*.json -t "$pkgdir/usr/share/vrturner/"
  install -Dm644 data/vrturner.desktop "$pkgdir/usr/share/applications/vrturner.desktop"
  for size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/hicolor/${size}x${size}/apps/vrturner.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/vrturner.png"
  done
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname/"
}
