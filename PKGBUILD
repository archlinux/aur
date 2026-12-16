# Maintainer: Eduard Tolosa <edu4rdshl@pm.me>

pkgname=nexus-launcher
pkgver=0.6.1
pkgrel=1
pkgdesc='Xbox-inspired launcher for Microsoft Store PC games on Linux, built on Xodus'
arch=(x86_64)
url='https://github.com/domsvoboda/nexus-launcher'
license=(MIT ISC CC0-1.0)
# openssl-3 and python are needed by the backend and the Proton runtimes that
# the launcher downloads
depends=(
  fontconfig
  gtk3
  libx11
  libxcursor
  libxi
  libxkbcommon
  libxkbcommon-x11
  openssl-3
  python
  wayland
  xdg-desktop-portal
  xdg-utils
)
makedepends=(
  cargo
  gst-plugins-bad-libs
  gst-plugins-base-libs
  json-glib
)
optdepends=(
  'org.freedesktop.secrets: keep the Xbox account signed in'
  'steam: Add to Steam integration'
  'lib32-glibc: run games with the Proton runtimes'
  'kdialog: native browser chooser on Plasma'
  'libpulse: overlay achievement sound'
  'pipewire-audio: overlay achievement sound'
  'gst-plugins-bad: Xbox party voice'
  'gst-plugins-base: Xbox party voice'
  'gst-plugins-good: Xbox party voice'
  'libnice: Xbox party voice'
)
conflicts=(xodus-nexus)
replaces=(xodus-nexus)
options=(!lto !debug)
install=$pkgname.install
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/native-v$pkgver.tar.gz"
  system-install.patch
  org.xodusgaming.nexus.desktop
)
sha256sums=('976bd3b6b5db98ef96b9bcb8c2e9e27dcf17972431e29ed6fd7ae910fdd60479'
            '035613f78777099f50315a9e7db886cd036bd0b1d6b9df6c650389f92d077be0'
            '95c2043dd74cc48c867c308acde9c5ab5ee8d23b3b970e813f5a625946fbc480')

prepare() {
  cd "$pkgname-native-v$pkgver"
  patch -Np1 -i ../system-install.patch
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-native-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # without this feature the profile is stored in the build directory
  cargo build --frozen --release --features appimage
}

package() {
  cd "$pkgname-native-v$pkgver"

  install -Dm755 target/release/nexus "$pkgdir/usr/bin/$pkgname"
  install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/org.xodusgaming.nexus.png"
  install -Dm644 -t "$pkgdir/usr/share/applications" "$srcdir/org.xodusgaming.nexus.desktop"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    LICENSE assets/icons/LICENSE-lucide.txt assets/audio/achievement-unlocked.txt
}
