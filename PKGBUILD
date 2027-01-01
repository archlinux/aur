_pkgname=swirl
pkgname=ovenling-$_pkgname
pkgver=0.1.1
pkgrel=1
pkgdesc='A radial command menu for X11 and Wayland with a visual egui editor'
arch=('x86_64')
url='https://github.com/Ovenling/Swirl'
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'CC-BY-4.0')
depends=(
  'curl' 'glibc' 'libgcc' 'fontconfig'
  'libx11' 'libxcb' 'libxcursor'
  'libxfixes' 'libxi' 'libxkbcommon'
  'libxrandr' 'libxrender' 'libglvnd'
  'systemd-libs' 'wayland'
)
makedepends=('cargo' 'git' 'pkgconf')
optdepends=(
  'glib2: open files and URLs with gio'
  'gtk3: launch desktop entries with gtk-launch'
  'pipewire: audio device discovery with pw-dump'
  'systemd: manage the daemon with the systemd user service'
  'wireplumber: audio controls with wpctl'
  'wl-clipboard: paste actions on Wayland'
  'xdg-desktop-portal: global shortcuts on supported desktops'
)
# GCC LTO objects from bundled Lua cannot be linked by Rust's LLVM linker.
options=('!debug' '!lto')
# Keep the license sources pinned to the ovenling-hotkeys revision in Cargo.lock.
_hotkeys_commit=b6ff4d7caf80a61c8f5fcc870fb89a9bf6d83372
source=(
  "$_pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-source.tar.gz"
  "ovenling-hotkeys-LICENSE::https://raw.githubusercontent.com/Ovenling/ovenling-hotkeys/$_hotkeys_commit/LICENSE"
  "xx-hotkey-v1.xml::https://raw.githubusercontent.com/Ovenling/ovenling-hotkeys/$_hotkeys_commit/protocols/xx-hotkey-v1.xml"
)
sha256sums=(
  'ba073b2450a21db6564512558c854db5f919879affc65cb8893b5d4a030c70d0'
  'df73f61e7059fd934d3a1f928600b3aab0b37e124b6689ded8f6c15a881dec71'
  'e2272a3961b8c908c3d7d9426c1f05192ee5afad57008aa4fdd11cfbea49bcfe'
)

prepare() {
  cd "$_pkgname-$pkgver-source"

  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"

  # Use Arch's private library directory and the font shipped with the source.
  sed -i \
    -e 's|/usr/libexec/swirl|/usr/lib/swirl|g' \
    -e 's|@INTER@|/usr/share/swirl/Inter-Regular.ttf|g' \
    packaging/native-launcher
  sed -i \
    -e 's|%h/.local/bin/|/usr/bin/|g' \
    -e '/^Type=exec$/a ExecStartPre=/usr/lib/swirl/seed-starter-menu.sh' \
    packaging/systemd/ing.ovenl.swirl.service
}

build() {
  cd "$_pkgname-$pkgver-source"

  export CARGO_TARGET_DIR=target
  export OVENLING_REVISION="v$pkgver"
  cargo build --release --frozen --workspace
}

check() {
  cd "$_pkgname-$pkgver-source"

  target/release/swirl-editor --help
}

package() {
  cd "$_pkgname-$pkgver-source"

  local exe size file
  local helpers="$pkgdir/usr/lib/$_pkgname"
  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  local examples="$pkgdir/usr/share/doc/$pkgname/examples"

  install -Dm755 target/release/libswirl_gui.so "$helpers/libswirl_gui.so"
  for exe in swirl swirld swirl-editor; do
    install -Dm755 "target/release/$exe" "$helpers/$exe"
    install -Dm755 packaging/native-launcher "$pkgdir/usr/bin/$exe"
  done
  install -m755 packaging/seed-starter-menu.sh "$helpers/"
  install -m644 data/menus/open-home.toml.in "$helpers/"
  install -Dm644 assets/fonts/inter/Inter-Regular.ttf \
    "$pkgdir/usr/share/$_pkgname/Inter-Regular.ttf"

  install -Dm644 packaging/systemd/ing.ovenl.swirl.service \
    "$pkgdir/usr/lib/systemd/user/ing.ovenl.swirl.service"
  install -Dm644 packaging/desktop/*.desktop -t "$pkgdir/usr/share/applications"
  for size in 16 24 32 48 64 128 256 512; do
    file="icons/hicolor/${size}x$size/apps/ing.ovenl.swirl.png"
    install -Dm644 "assets/$file" "$pkgdir/usr/share/$file"
  done

  install -Dm644 LICENSE packaging/THIRD-PARTY-NOTICES.txt -t "$licenses"
  install -m644 assets/fonts/inter/LICENSE.txt "$licenses/Inter-LICENSE"
  install -m644 assets/fonts/lucide/LICENSE "$licenses/Lucide-LICENSE"
  install -m644 assets/twemoji/NOTICE.txt "$licenses/Twemoji-NOTICE.txt"
  install -m644 assets/twemoji/LICENSE-GRAPHICS "$licenses/Twemoji-LICENSE-GRAPHICS"
  install -m644 vendor/egui-winit/LICENSE-MIT "$licenses/egui-winit-LICENSE-MIT"
  install -m644 vendor/egui-winit/LICENSE-APACHE "$licenses/egui-winit-LICENSE-APACHE"
  install -m644 "$srcdir/ovenling-hotkeys-LICENSE" "$licenses/ovenling-hotkeys-LICENSE"
  install -m644 "$srcdir/xx-hotkey-v1.xml" "$licenses/xx-hotkey-v1.xml"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 data/hyprland/{swirl.lua,swirl.conf,layer-rules.lua} \
    -t "$examples/hyprland"
  install -Dm644 data/mangowc/swirl.conf -t "$examples/mangowc"
  install -Dm644 data/menus/main.toml -t "$examples/menus"
  install -m644 examples/config.example.toml "$examples/config.toml"
}
