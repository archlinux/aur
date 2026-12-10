# Maintainer: massiveadam <massiveadam@users.noreply.github.com>
pkgname=massiveeq-git
pkgver=1.2.1.r347.ge0a8e23
pkgrel=1
pkgdesc='Per-device parametric EQ for PipeWire, with a GTK4 editor'
arch=('x86_64')
url='https://github.com/massiveadam/massiveeq'
license=('MIT')
depends=('pipewire>=1:1.4' 'libpipewire' 'wireplumber>=0.5' 'gtk4>=4.18' 'libadwaita>=1.8' 'glib2' 'cairo' 'gdk-pixbuf2' 'graphene' 'libsndfile' 'libsamplerate' 'curl' 'glibc' 'libgcc' 'hicolor-icon-theme' 'inter-font')
makedepends=('cargo' 'clang' 'git')
checkdepends=('python')
optdepends=('carla: native VST3/LV2 microphone plugin hosting'
            'pipewire-jack: independent microphone plugin routing'
            'python: microphone companion'
            'lsp-plugins-lv2: microphone EQ, gate and compressor'
            'noise-suppression-for-voice: microphone RNNoise noise reduction')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
# makepkg's lto builds ring's C code as GCC LTO objects, which Rust's
# default linker (rust-lld) cannot read.
options=('!debug' '!lto')
install=massiveeq.install
source=("$pkgname::git+https://github.com/massiveadam/massiveeq.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  # Base on the latest desktop tag (vX.Y.Z); android-v* and macos-v* tags
  # version other apps. Count every commit so pkgver never goes backwards.
  local _tag
  _tag=$(git describe --tags --abbrev=0 --match 'v[0-9]*')
  printf '%s.r%s.g%s' "${_tag#v}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)" |
    sed 's/-/./g'
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # The desktop packages only; the workspace also holds the Android library.
  cargo build --release --frozen \
    -p massiveeq -p massiveeqd -p massiveeq-tray -p massiveeqctl
}

check() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --workspace --exclude massiveeq-android --release --frozen
  PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_microphone.py -v
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/massiveeq "$pkgdir/usr/bin/massiveeq"
  install -Dm755 target/release/massiveeqd "$pkgdir/usr/bin/massiveeqd"
  install -Dm755 target/release/massiveeq-tray "$pkgdir/usr/bin/massiveeq-tray"
  install -Dm755 target/release/massiveeqctl "$pkgdir/usr/bin/massiveeqctl"
  install -Dm755 packaging/massiveeq-input "$pkgdir/usr/bin/massiveeq-input"
  install -Dm644 packaging/massiveeq-input.service "$pkgdir/usr/lib/systemd/user/massiveeq-input.service"
  install -Dm644 packaging/input/input.json "$pkgdir/usr/share/massiveeq/input/input.json"
  install -Dm644 docs/microphone-plugins.md "$pkgdir/usr/share/doc/${pkgname%-git}/microphone-plugins.md"
  install -Dm644 docs/personal-eq.md "$pkgdir/usr/share/doc/${pkgname%-git}/personal-eq.md"
  install -Dm644 packaging/massiveeq.service "$pkgdir/usr/lib/systemd/user/massiveeq.service"
  install -Dm644 packaging/massiveeq-tray.service "$pkgdir/usr/lib/systemd/user/massiveeq-tray.service"
  install -Dm644 packaging/org.massiveeq.Service1.service "$pkgdir/usr/share/dbus-1/services/org.massiveeq.Service1.service"
  install -Dm644 packaging/org.massiveeq.MassiveEQ.desktop "$pkgdir/usr/share/applications/org.massiveeq.MassiveEQ.desktop"
  install -Dm644 packaging/org.massiveeq.MassiveEQ.metainfo.xml "$pkgdir/usr/share/metainfo/org.massiveeq.MassiveEQ.metainfo.xml"
  install -Dm644 packaging/org.massiveeq.MassiveEQ.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.massiveeq.MassiveEQ.svg"
  install -Dm644 packaging/waybar/tray.jsonc "$pkgdir/usr/share/massiveeq/waybar/tray.jsonc"
  install -Dm644 docs/waybar-omarchy.md "$pkgdir/usr/share/doc/${pkgname%-git}/waybar-omarchy.md"
  install -dm755 "$pkgdir/usr/share/massiveeq/noctalia-v4/massiveeq"
  cp -a packaging/noctalia-v4/massiveeq/. "$pkgdir/usr/share/massiveeq/noctalia-v4/massiveeq/"
  install -dm755 "$pkgdir/usr/share/massiveeq/noctalia-v5/massiveeq"
  cp -a packaging/noctalia-v5/massiveeq/. "$pkgdir/usr/share/massiveeq/noctalia-v5/massiveeq/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
