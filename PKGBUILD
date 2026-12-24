# Maintainer: Nitin Shankar Madhu
pkgname=runecord-git
_pkgname=runecord
pkgver=0.3.2.r90.g0742121
pkgrel=1
pkgdesc='Unofficial Discord client for Linux built on the Rune GPU UI (user-token client; may violate Discord ToS)'
arch=('x86_64')
url='https://github.com/chess10kp/runecord'
license=('GPL-3.0-or-later')
depends=('dbus' 'systemd-libs' 'vulkan-icd-loader' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
makedepends=('cargo' 'git')
optdepends=('gnome-keyring: store the login token in the system keyring'
            'kwallet: store the login token in the system keyring'
            'xdg-desktop-portal: attach files with the file picker (needs a FileChooser backend such as xdg-desktop-portal-gtk)'
            'gst-plugins-good: play video and audio link previews'
            'gst-plugins-base: play Ogg audio previews'
            'gst-libav: play H.264 video and AAC audio previews')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git" 'runecord.desktop' 'runecord.svg')
sha256sums=('SKIP'
            '236672ce6a071d3d6ee5cf7407aec8d9ca96b70abea66cbef38b859d386ec595'
            '5f6a44d988826c6fc7e11d290502d3eeb231663cc08735d3eafd596f568b8cea')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(grep -m1 '^version' Cargo.toml | cut -d'"' -f2)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$_pkgname"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/$_pkgname "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/runecord.desktop" "$pkgdir/usr/share/applications/runecord.desktop"
  install -Dm644 "$srcdir/runecord.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/runecord.svg"
}
