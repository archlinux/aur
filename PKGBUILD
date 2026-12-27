# Maintainer: Gotigin Software & Hardware Private Limited <support at gotigin dot com>
# Builds GhalBol on your computer, from the published source. ghalbol-bin installs the ready file.
# scripts/linux/publish_aur.sh of the app's repository fills in the version, the checksum and the
# lists of packages.

pkgname=ghalbol
pkgver=1.1.0
pkgrel=1
pkgdesc='GhalBol messenger with encrypted voice, video and text'
arch=('x86_64')
url='https://ghalbol.com'
license=('MIT' 'Apache-2.0')
depends=(
  'alsa-lib'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libpulse'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'openssl'
  'wayland'
  'xdg-utils'
  'desktop-file-utils'
  'hicolor-icon-theme'
)
makedepends=(
  'alsa-lib'
  'clang'
  'cmake'
  'git'
  'libpulse'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'pkgconf'
  'rust'
  'wayland'
)
optdepends=(
  'tor: local Tor after a classified block of the GhalBol servers'
)
install=ghalbol.install
# makepkg's default lto and --as-needed drop the native static libraries this app links.
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/gotigin/ghalbol/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4cccce7c8a7cf3cfd243931793f51ac9a7d2dc7afa4eddf7f34cc039b9ac90f6')

_settings() {
  cd "$srcdir/$pkgname-$pkgver"
  # The build changes the source of one library (patches/makepad), so it has a cargo folder of its
  # own and leaves the one in your home folder alone.
  export CARGO_HOME="$srcdir/cargo-home" CARGO_TARGET_DIR="$srcdir/target"
  export RUSTUP_TOOLCHAIN=stable
  export LDFLAGS="${LDFLAGS:-} -Wl,--no-as-needed"
  export GHALBOL_ROOT="$PWD" GHALBOL_APP_DIR="$PWD/apps/ghalbol"
  export GHALBOL_ENV_DIR="$GHALBOL_APP_DIR/env"
  source scripts/load-ghalbol-env.sh
  source scripts/desktop-resources.sh
  source scripts/desktop-ids.sh
  source scripts/cargo-target-dir.sh
  source scripts/makepad-text-patches.sh
  source scripts/linux/stage-system-root.sh
  load_ghalbol_env production
  makepad_enable_package_dir
}

prepare() {
  _settings
  # For all systems, not only this one: the scripts ask cargo for the whole list of libraries.
  cargo fetch --locked
  export CARGO_NET_OFFLINE=true
  ensure_makepad_text_patches --release
}

build() {
  _settings
  cargo build --frozen --release -p ghalbol_app
}

package() {
  _settings
  export CARGO_NET_OFFLINE=true
  stage_linux_system_root "$pkgdir" "$CARGO_TARGET_DIR/release/ghalbol-app"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
