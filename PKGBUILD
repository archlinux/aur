pkgname=sidepanel-git
_repo=live-meeting-assistant
_sherpa=sherpa-onnx-v2.0.1-linux-x64-shared-lib
pkgver=r442.15c586d
pkgrel=1
pkgdesc="Live meeting subtitles and on-demand answers in an overlay hidden from screen capture"
arch=(x86_64)
url="https://github.com/paranoica/live-meeting-assistant"
license=(AGPL-3.0-or-later MIT Apache-2.0 OFL-1.1)
depends=(ca-certificates glibc libgcc libstdc++ glib2 cairo gdk-pixbuf2 gtk3 webkit2gtk-4.1 libsoup3 wayland libxkbcommon-x11 libpipewire pipewire vulkan-icd-loader hicolor-icon-theme xdg-desktop-portal)
makedepends=(git cargo clang cmake pkgconf shaderc vulkan-headers)
optdepends=(
  'sidepanel-hyprland-stealth-git: hide the overlay from screen sharing on Hyprland'
  'mutter-lma: hide the overlay from screen sharing on GNOME'
  'poppler: read PDF documents for the model'
  'ollama: answers from a local model without an API key'
)
provides=(sidepanel)
conflicts=(sidepanel)
options=(!lto)
source=("$_repo::git+$url.git"
        "https://github.com/k2-fsa/sherpa-onnx/releases/download/v2.0.1/$_sherpa.tar.bz2")
sha256sums=(SKIP
            532c45bbd41036d83cd70606797529aa8086c2053395a58967736c727625b120)

pkgver() {
  cd "$_repo"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_repo"
  grep -A1 '^name = "sherpa-onnx-sys"$' Cargo.lock | grep -qx 'version = "2.0.1"' \
    || { echo "Cargo.lock wants another sherpa-onnx-sys; update _sherpa and its checksum" >&2; return 1; }
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_HOME="$srcdir/cargo-home"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  apps/lma-desktop/packaging/patch-crates.sh "$CARGO_HOME"/registry/src/*/
  rm -rf target/*/build/whisper-rs-sys-*
}

build() {
  cd "$_repo"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_HOME="$srcdir/cargo-home"
  export CARGO_TARGET_DIR="$srcdir/$_repo/target"
  export SHERPA_ONNX_LIB_DIR="$srcdir/$_sherpa/lib"
  cargo build --frozen --release -p lma-desktop -p lma
}

package() {
  cd "$_repo"
  install -Dm755 target/release/lma-desktop target/release/lma -t "$pkgdir/usr/bin/"
  install -Dm755 target/release/libsherpa-onnx-c-api.so target/release/libonnxruntime.so -t "$pkgdir/usr/lib/lma/"
  install -Dm644 apps/lma-desktop/packaging/io.github.sidepanel.App.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 assets/brand/lma-icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.sidepanel.App.svg"
  install -Dm644 apps/lma-desktop/packaging/sidepanel.service -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 LICENSE apps/lma-desktop/ui/fonts/OFL-*.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
