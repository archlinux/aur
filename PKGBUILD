# Maintainer: Sokpiseth Thin <sokpiseth.thin@gmail.com>
pkgname=rustzone
pkgver=0.9.7
pkgrel=1
pkgdesc="Native student client for DMU LearningZone"
arch=('x86_64')
url="https://github.com/qwlsp/rustzone"
license=('MIT')
# Native TLS objects do not link reliably with makepkg's C/C++ LTO flags.
# Debug info makes the final link need more memory than most computers have.
options=('!lto' '!debug')
depends=(
  'dbus'
  'gstreamer'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-libav'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'openssl'
  'vulkan-icd-loader'
  'xdg-utils'
)
makedepends=('cargo' 'clang' 'git' 'pkgconf')
optdepends=(
  'gst-plugins-bad: additional lecture video/audio codec support'
  'python-gobject: default application icons and hosted tool windows (with gtk3)'
  'gtk3: default application icons and hosted tool windows (with python-gobject)'
  'webkit2gtk-4.1: embedded authenticated LearningZone tool windows'
  'libsoup3: cookie injection for embedded LearningZone tool windows'
  'wl-clipboard: copy/paste files on Wayland'
  'xclip: copy/paste files on X11'
  'chromium: 1-click DMU SSO sign-in popup'
  'libsecret: store DMU credentials in the system keyring'
  'libnotify: desktop notifications for new grades, slides, and announcements'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c41df3e5868df6a216934c4d38ba899118d5b74675babb93c08d4e7cb6ac974c')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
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
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "packaging/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 "packaging/$pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" packaging/rustzone-sync.service packaging/rustzone-sync.timer
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "THIRD_PARTY_NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}
