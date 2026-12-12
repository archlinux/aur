# Maintainer: Cláudio "Patola" Sampaio <https://github.com/Patola>
#
# Release package, built from a tagged version's source tarball (AUR:
# vrturner). In vrturner's source, the release workflow sets pkgver from the
# tag and fills in the checksum; the PKGBUILD attached to each GitHub release
# is the finished one. For the latest commit instead: vrturner-git.

pkgname=vrturner
pkgver=0.1.3
pkgrel=1
pkgdesc="Smooth or snap turning on the right stick for any PC VR game, on SteamVR and WiVRn"
arch=('x86_64')
url="https://github.com/Patola/vrturner"
license=('GPL-3.0-or-later')
# openxr: the OpenXR loader, loaded at run time (so namcap doesn't see it).
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'openvr' 'openxr' 'qt6-base'
         'qt6-declarative')
makedepends=('cargo')
optdepends=('steam: for the SteamVR backend (SteamVR is installed through Steam)'
            'wivrn-server: for the WiVRn backend')
# The C++ parts (OpenVR layer, CXX-Qt) end up in static archives linked by
# rustc; GCC's LTO objects in those don't link reliably.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('afbf87087dacd75b8863db6c2f378da6d27618413b6f1c146c14e2c2bca93468')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/vrturner "$pkgdir/usr/bin/vrturner"
  # SteamVR action manifest and default controller bindings
  install -Dm644 resources/*.json -t "$pkgdir/usr/share/vrturner/"
  install -Dm644 data/vrturner.desktop "$pkgdir/usr/share/applications/vrturner.desktop"
  for size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/hicolor/${size}x${size}/apps/vrturner.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/vrturner.png"
  done
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
