# Maintainer: wsyzbsj <wsyzbsj at gmail dot com>

pkgname=libre-panel
pkgver=1.0.0
pkgrel=1
pkgdesc='System monitor and theme editor for USB sensor displays'
arch=('x86_64')
url='https://github.com/syntensa/libre-panel'
license=('GPL-3.0-or-later' 'MIT' 'Apache-2.0' 'OFL-1.1' 'CC0-1.0')
depends=('cairo' 'dbus' 'ffmpeg' 'freetype2' 'fribidi' 'gdk-pixbuf2' 'glib2' 'glibc'
         'gtk3' 'harfbuzz' 'hicolor-icon-theme' 'libayatana-appindicator' 'libgcc'
         'libjpeg-turbo' 'libsoup3' 'libwebp' 'python' 'python-numpy' 'python-pillow' 'python-psutil' 'sqlite'
         'webkit2gtk-4.1' 'x264' 'xdg-utils')
makedepends=('cargo' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=(
  'gst-plugin-pipewire: Wayland screen capture'
  'gst-plugins-good: Crop Wayland screen captures to fill the panel'
  'iw: Wi-Fi link speed'
  'libpulse: Volume and microphone controls via pactl'
  'nvidia-utils: NVIDIA GPU sensors via NVML'
  'playerctl: Media playback information via MPRIS'
  'python-pyserial: Serial port discovery in Python plugins'
  'python-pyusb: USB device discovery in Python plugins'
  'wireplumber: Volume and microphone controls via wpctl'
  'xorg-xprop: Window discovery on X11'
  'xorg-xrandr: Monitor discovery and virtual displays on X11'
)
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'libjpeg8.patch')
sha256sums=('8d9b46f2dbc027d3cc125527efc7ea33018da4cf5cdbbb511a6c98b6ac8d45e1'
            'ef80012d562e6c583efc5c71457ed8de0992ca51730e9b414c0688e29e8672bf')

prepare() {
  cd "$pkgname-$pkgver"
  # Match the Rust FFI to Arch libjpeg-turbo (JPEG_LIB_VERSION 80).
  patch -Np1 -i "$srcdir/libjpeg8.patch"
  local project
  for project in rust engine; do
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu" --manifest-path "$project/Cargo.toml"
  done
}

build() {
  cd "$pkgname-$pkgver"
  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1 CARGO_NET_OFFLINE=true
  cargo build --frozen --release --manifest-path rust/Cargo.toml \
    -p libre-panel -p libre-panel-desktop --bin libre-panel --bin libre-panel-window --bin libre-panel-tray
  cargo build --frozen --release --manifest-path engine/Cargo.toml
  python -m build --wheel --no-isolation
  python packaging/rust_licenses.py -o THIRD-PARTY-RUST.txt
  (cd packaging && python -B -c 'import add_engine; print(add_engine.crate_notices())') > libre-panel-engine-crates.txt
}

check() {
  cd "$pkgname-$pkgver"
  export LIBRE_PANEL_HOME="$srcdir/test-home"
  unset LP_LIBJPEG LIBRE_PANEL_DATA
  local app=rust/target/release/libre-panel
  "$app" version | grep -Fx "libre-panel $pkgver"
  "$app" render --demo --theme lumen --output "$srcdir/frame.png"
  python -c 'from PIL import Image; im = Image.open("../frame.png"); assert im.size == (1920, 480); im.verify()'
  "$app" udev-rules | cmp - data/assets/60-libre-panel.rules
  engine/target/release/libre-panel-engine version

  # A missing decoder produces a valid but black preview, so inspect the pixels.
  mkdir -p "$srcdir/jpeg-test"
  cp data/assets/earth/day.jpg "$srcdir/jpeg-test/"
  cat > "$srcdir/jpeg-test/theme.json" <<'JSON'
{"format":"libre-panel-theme/1","name":"JPEG test","display":{"width":480,"height":240},
 "background":{"color":"#000000","image":"day.jpg"},"widgets":[]}
JSON
  "$app" preview "$srcdir/jpeg-test" -o "$srcdir/jpeg.png"
  python -c 'from PIL import Image; assert Image.open("../jpeg.png").convert("L").getextrema()[1] > 100'
}

package() {
  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  cd "$pkgname-$pkgver"
  install -Dm755 rust/target/release/libre-panel{,-window,-tray} \
    engine/target/release/libre-panel-engine -t "$pkgdir/usr/bin"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 data/assets/60-libre-panel.rules -t "$pkgdir/usr/lib/udev/rules.d"
  install -Dm644 packaging/icons/libre-panel-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
  install -Dm644 packaging/linux/libre-panel.desktop -t "$pkgdir/usr/share/applications"
  sed -i 's/^Exec=libre-panel$/Exec=libre-panel tray/' "$pkgdir/usr/share/applications/$pkgname.desktop"

  install -Dm644 NOTICE.md LICENSE THIRD-PARTY-RUST.txt libre-panel-engine-crates.txt -t "$licenses"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
