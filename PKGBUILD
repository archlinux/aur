# Maintainer: Radim Vančo (FoxKyong) <radim.vanco@jifox.cz>

pkgname=armbian-imager
pkgver=2.6.0
pkgrel=1
pkgdesc='Flash Armbian OS images to SD cards and USB drives'
arch=('x86_64')
url='https://github.com/armbian/imager'
# CC-BY-4.0: flag graphics from Twemoji, MIT: the ext4 library
license=('GPL-2.0-or-later AND MIT AND CC-BY-4.0')
# udisks2: opens the target drive, called over D-Bus
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
         'libgcc' 'libsoup3' 'udisks2' 'webkit2gtk-4.1')
makedepends=('cargo' 'cargo-about' 'nodejs' 'npm')
# lto: Rust cannot link the C libraries when GCC compiles them to its own bytecode
options=('!debug' '!lto')
# Upstream deletes old releases together with their tags
_commit=2d7d57099f976ca3c66721983b27cbc7a0197a77
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz"
        'system-cargo-about.patch'
        'armbian-imager.desktop')
sha256sums=('16e542d5b900ef4c76310fe3be1167f6b56b3aa43a7100b7a1b949197d55d9b5'
            '73c7edb06e432a7ee2d74527e4e540d3e02e023b92d9a925f83487aa0420ccf2'
            '017b4480df0e4c0f0247ba0a464a4f86272896d7a47ed98044cd9e434db28f12')

prepare() {
  cd "imager-$_commit"

  # Use the system cargo-about instead of downloading a prebuilt one
  patch -Np1 -i ../system-cargo-about.patch

  # Upstream sets the version in CI
  sed -i "s/\"version\": \"[0-9.]*\"/\"version\": \"$pkgver\"/" package.json src-tauri/tauri.conf.json
  sed -i "s/^version = \".*\"/version = \"$pkgver\"/" src-tauri/Cargo.toml
  sed -i "/^name = \"$pkgname\"$/{n;s/.*/version = \"$pkgver\"/}" src-tauri/Cargo.lock

  # No install scripts: the build does not need them
  npm ci --ignore-scripts --no-audit --no-fund --cache "$srcdir/npm-cache"

  export RUSTUP_TOOLCHAIN=stable
  # Without --target: cargo-about needs the crates of all systems
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml
}

build() {
  cd "imager-$_commit"
  export RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true

  # The list of libraries and their licenses, shown in the application
  npm run licenses
  npm run build

  # Plain cargo instead of the prebuilt Tauri CLI, which is only needed for bundles
  cargo build --frozen --release --manifest-path src-tauri/Cargo.toml
}

check() {
  cd "imager-$_commit"
  export RUSTUP_TOOLCHAIN=stable CARGO_PROFILE_DEV_DEBUG=0
  npm test

  cargo test --frozen --manifest-path src-tauri/Cargo.toml
}

package() {
  cd "imager-$_commit/src-tauri"
  install -Dm755 -t "$pkgdir/usr/bin" "target/release/$pkgname"
  install -Dm644 -t "$pkgdir/usr/share/applications" "$srcdir/armbian-imager.desktop"
  # Access to Qualcomm boards in EDL mode
  install -Dm644 -t "$pkgdir/usr/lib/udev/rules.d" packaging/70-armbian-imager-edl.rules
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" packaging/copyright

  local _size
  for _size in 32x32 64x64 128x128; do
    install -Dm644 "icons/$_size.png" "$pkgdir/usr/share/icons/hicolor/$_size/apps/$pkgname.png"
  done
  install -Dm644 icons/128x128@2x.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
  install -Dm644 icons/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
}
