# Maintainer: Praneeth Ashok Kumar <praneethashok14@gmail.com>
pkgname=nexus-hub
_pkgname=nexus
pkgver=1.4.0
pkgrel=1
pkgdesc="Productivity hub for KDE Plasma: AI chat with tools, a top-of-screen notch with shelf, LocalSend and AirDrop file sharing, Virtual Desktop (devices as mirrors and extra displays), system monitor, clipboard history and automation"
arch=('x86_64')
url="https://github.com/praneethashok14/nexus-hub"
# NEXUS is MIT; the small AirDrop helper script is GPL-3.0-or-later (it imports OpenDrop).
license=('MIT' 'GPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3' 'gtk-layer-shell' 'libayatana-appindicator' 'dbus' 'xdg-utils' 'hicolor-icon-theme' 'gcc-libs' 'glibc'
         'gstreamer' 'gst-plugins-base-libs' 'gst-plugins-base' 'gst-plugin-pipewire')
makedepends=('git' 'cargo' 'npm')
optdepends=('kwallet: store API keys in KDE Wallet (or any Secret Service provider)'
            'ollama: run AI models locally'
            'plasma-workspace: Klipper clipboard history in the background, notifications'
            'dolphin: Show in folder for Shelf items'
            'networkmanager: network name in the Notch'
            'spectacle: screenshot quick actions'
            'konsole: terminal quick actions and pacman shortcuts'
            'kinfocenter: system information quick action'
            'pacman-contrib: count waiting updates in the Arch tools extension'
            'pciutils: show GPU model names'
            'nvidia-utils: live NVIDIA GPU stats'
            'python: AirDrop in NEXUS Drop (with OpenDrop 0.16+ and OWL, see the README)'
            'iw: check whether the Wi-Fi card can do AirDrop (monitor mode)'
            'libkscreen: show and arrange displays in Virtual Desktop (kscreen-doctor)'
            'xdg-desktop-portal-kde: share the screen and make extra displays for Virtual Desktop devices'
            'gst-plugins-ugly: x264 CPU video encoder for Virtual Desktop'
            'gst-plugins-bad: VA-API (Intel/AMD) and NVENC (NVIDIA) video encoders for Virtual Desktop')

options=('!lto')
source=("$_pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
  cd "$_pkgname"
  npm ci --no-audit --no-fund
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml --target "$(rustc -vV | sed -n 's/host: //p')"
  cargo fetch --locked --manifest-path vd/Cargo.toml --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  npm run build
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --manifest-path src-tauri/Cargo.toml --features tauri/custom-protocol
  # NEXUS Virtual Desktop host service (own crate, own lock file)
  CARGO_TARGET_DIR=target-vd cargo build --frozen --release --manifest-path vd/Cargo.toml
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --manifest-path src-tauri/Cargo.toml
  CARGO_TARGET_DIR=target-vd cargo test --frozen --manifest-path vd/Cargo.toml
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/nexus "$pkgdir/usr/bin/nexus"
  install -Dm644 data/io.github.praneethashok14.nexus.desktop "$pkgdir/usr/share/applications/io.github.praneethashok14.nexus.desktop"
  # Lets Plasma's kglobalaccel pick up the default Meta+Space shortcut for Nexus Search
  install -d "$pkgdir/usr/share/kglobalaccel"
  ln -s /usr/share/applications/io.github.praneethashok14.nexus.desktop "$pkgdir/usr/share/kglobalaccel/io.github.praneethashok14.nexus.desktop"
  for size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/nexus-$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/nexus.png"
  done
  for ext in extensions/*/; do
    install -Dm644 "$ext/manifest.json" "$pkgdir/usr/share/nexus/extensions/$(basename "$ext")/manifest.json"
  done
  # NEXUS Drop: Dolphin's "Send with NEXUS Drop" and the AirDrop helper (GPL-3.0-or-later)
  install -Dm644 data/io.github.praneethashok14.nexus-drop.desktop "$pkgdir/usr/share/kio/servicemenus/io.github.praneethashok14.nexus-drop.desktop"
  install -Dm755 data/drop/nexus-airdrop-bridge.py "$pkgdir/usr/share/nexus/drop/nexus-airdrop-bridge.py"
  # NEXUS Virtual Desktop: the host service (runs as the user, started by NEXUS when turned on)
  install -Dm755 target-vd/release/nexus-vd-host "$pkgdir/usr/lib/nexus/nexus-vd-host"
  install -Dm644 data/nexus-vd.service "$pkgdir/usr/lib/systemd/user/nexus-vd.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
