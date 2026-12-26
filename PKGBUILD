# Maintainer: Akari Tsuyukusa <akkun11.open@gmail.com>
# Maintainer: 371tti <109227273+371tti@users.noreply.github.com>
# SPDX-License-Identifier: 0BSD

pkgname=axial-git
pkgver=r277.g13e807f74e
pkgrel=1
pkgdesc='Vulkan Wayland compositor with a shared desktop and independent viewports'
arch=(x86_64)
url='https://github.com/371tti/axial'
license=(Apache-2.0)
depends=(bash cairo dbus fontconfig glibc libevdev libgcc libinput libxcb libxkbcommon libxkbcommon-x11 mesa seatd systemd-libs vulkan-icd-loader wayland)
makedepends=(cargo cmake git python shader-slang)
optdepends=(
  'alacritty: default Super+Enter terminal'
  'ananicy-cpp: apply the system LowLatency_RT profile to Axial'
  'dux-shell: optional desktop panel, launcher and clipboard history'
  'konsole: default Home+Enter terminal'
  'fcitx5: default input method'
  'grim: Print Screen screenshots'
  'shader-slang: compile custom shaders'
  'wireplumber: volume keys via wpctl'
  'xorg-xwayland: X11 application support'
  'xdg-desktop-portal-gtk: desktop portals'
  'xdg-desktop-portal-wlr: screen sharing'
  'xdg-utils: open the project link from Axial Info'
  'zenity: screen sharing picker'
)
install=axial.install
backup=('etc/ananicy.d/50-axial.rules')
# GCC LTO objects from aws-lc-sys cannot be linked by rust-lld.
options=(!lto)

provides=("axial=$pkgver")
conflicts=(axial)
source=("axial::git+$url.git#branch=master" axial-session axial.desktop)
sha256sums=('SKIP'
            '33c9db4efeb1946a6a586e92788013a98438dab3b23da936fcc86794cca363f4'
            '739da014230f3a77aebfdee6fbfbf63d6a257e07b177475fbc44d098477d0a71')

pkgver() {
  cd axial
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=10 HEAD)"
}

prepare() {
  cd axial
  cargo fetch --locked --target host-tuple
}

build() {
  cd axial
  python3 packaging/cargo.py build --release --frozen --target-dir target -p axial -p axial-ui -p axial-rd-server -p axial-rd-client -p axial-mcp
}

check() {
  cd axial
  target/release/axial --check-config --config config.yaml
  target/release/axial-ui --help >/dev/null
  target/release/axial-rd-client --help >/dev/null
}

package() {
  install -Dm755 axial-session -t "$pkgdir/usr/bin"
  install -Dm644 axial.desktop -t "$pkgdir/usr/share/wayland-sessions"
  cd axial
  install -Dm755 target/release/{axial,axial-ui,axial-rd-server,axial-rd-client,axial-mcp} -t "$pkgdir/usr/bin"
  install -Dm644 third_party/udev-gothic/LICENSE third_party/udev-gothic/source/LICENSE_* -t "$pkgdir/usr/share/licenses/axial/udev-gothic"
  install -Dm644 third_party/aosp-cursors/{LICENSE,NOTICE} -t "$pkgdir/usr/share/licenses/axial/aosp-cursors"
  local icons="$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 images/axial.svg -t "$icons"
  ln -s axial.svg "$icons/axial-settings.svg"
  ln -s axial.svg "$icons/axial-wmc.svg"
  install -Dm644 session/*.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 session/axial.rules "$pkgdir/etc/ananicy.d/50-axial.rules"
  install -Dm644 session/xdg-desktop-portal-wlr.ini -t "$pkgdir/usr/share/axial"
  install -Dm644 session/xdg-desktop-portal/axial-portals.conf -t "$pkgdir/usr/share/xdg-desktop-portal"
  install -Dm644 session/dbus-1/services/*.service -t "$pkgdir/usr/share/axial/dbus-1/services"
  install -Dm644 config.yaml rd.yaml wmc.yaml examples/dms.yaml -t "$pkgdir/usr/share/doc/axial/examples"
  install -Dm644 examples/shaders/*.slang -t "$pkgdir/usr/share/doc/axial/examples/shaders"
}
