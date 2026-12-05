# Maintainer: Bryan Rafael <brthy467@gmail.com>

pkgname=synca
pkgver=1.0.1
pkgrel=1
pkgdesc="Simple, lightweight, open source file synchronization client (source build)"
arch=('x86_64')
url="https://github.com/bryanrafaelbueno/Synca"
license=('MIT')
depends=('webkit2gtk-4.1' 'libnm' 'gtk3' 'libappindicator-gtk3' 'librsvg')
makedepends=('go' 'nodejs' 'npm' 'rust' 'cargo')
install="${pkgname}.install"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d784f425b308f9557403d7bb7186d35b7a121530c5418ca98c7403af24ca4431')

prepare() {
  cd "Synca-$pkgver/desktop"
  npm ci
}

build() {
  cd "Synca-$pkgver"

  # Optional local OAuth overrides. Release builds of synca-bin already carry
  # the public desktop client credentials; source builds can use their own
  # Google Cloud project credentials through a .env file or the environment.
  if [ -f "$startdir/.env" ]; then
    set -a
    # shellcheck disable=SC1091
    . "$startdir/.env"
    set +a
  fi

  # 1. Build the Go daemon (Tauri sidecar).
  export CGO_ENABLED=0
  cd daemon
  mkdir -p ../bin
  ldflags=()
  if [ -n "${GOOGLE_CLIENT_SECRET:-}" ]; then
    ldflags=(-ldflags "-X github.com/synca/daemon/internal/auth.googleClientSecret=$GOOGLE_CLIENT_SECRET")
  fi
  go build "${ldflags[@]}" \
    -o ../bin/synca-daemon-x86_64-unknown-linux-gnu ./cmd/synca
  cd ..

  # 2. Build the React frontend.
  cd desktop
  npm run build

  # 3. Build the native Tauri host without invoking the bundler.
  cd src-tauri
  cargo build --release --locked --features custom-protocol
}

package() {
  cd "Synca-$pkgver"

  # Native UI binary.
  install -Dm755 "desktop/src-tauri/target/release/synca" \
    "$pkgdir/usr/bin/synca"

  # Daemon sidecar and the stable name used by the systemd unit.
  install -Dm755 "bin/synca-daemon-x86_64-unknown-linux-gnu" \
    "$pkgdir/usr/bin/synca-daemon-x86_64-unknown-linux-gnu"
  ln -s "synca-daemon-x86_64-unknown-linux-gnu" \
    "$pkgdir/usr/bin/synca-daemon"

  # Desktop entry.
  install -Dm644 /dev/stdin \
    "$pkgdir/usr/share/applications/synca.desktop" << 'EOF'
[Desktop Entry]
Name=Synca
Comment=Lightweight Google Drive sync client
Exec=synca
Icon=synca
Terminal=false
Type=Application
Categories=Utility;Network;
StartupWMClass=synca
EOF

  # Icons.
  for size in 32 64 128; do
    icon="desktop/src-tauri/icons/${size}x${size}.png"
    if [ -f "$icon" ]; then
      install -Dm644 "$icon" \
        "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/synca.png"
    fi
  done
  if [ -f "desktop/src-tauri/icons/128x128@2x.png" ]; then
    install -Dm644 "desktop/src-tauri/icons/128x128@2x.png" \
      "$pkgdir/usr/share/icons/hicolor/256x256/apps/synca.png"
  fi
  if [ -f "desktop/src-tauri/icons/icon.png" ]; then
    install -Dm644 "desktop/src-tauri/icons/icon.png" \
      "$pkgdir/usr/share/icons/hicolor/512x512/apps/synca.png"
  fi

  # Systemd user service.
  install -Dm644 "desktop/src-tauri/packaging/synca.service" \
    "$pkgdir/usr/lib/systemd/user/synca.service"
}
