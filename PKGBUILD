# Maintainer: Sheikh Limon <sheikhlimon404@gmail.com>

pkgname=goose-desktop
pkgver=1.64.0
pkgrel=2
pkgdesc="Goose Desktop (built from source) - an open source, extensible AI agent that goes beyond code suggestions - install, execute, edit, and test with any LLM"
arch=("x86_64")
url="https://github.com/aaif-goose/goose"
license=("Apache-2.0")
depends=(
  "glibc"
  "libgcc"
  "libstdc++"
  "gtk3"
  "libnotify"
  "nss"
  "xdg-utils"
  "at-spi2-core"
  "libdrm"
  "mesa"
  "libxcb"
  "alsa-lib"
  "trash-cli"
  "vulkan-icd-loader"
)
optdepends=("libcups: printing support")
makedepends=(
  "cargo"
  "clang"
  "cmake"
  "nodejs"
  "pnpm"
  "just"
  "vulkan-headers"
  "shaderc"
)

# LTO breaks sqlx/sqlite linkage
options=("!lto" "!debug")
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/aaif-goose/goose/archive/refs/tags/v${pkgver}.tar.gz"
)
b2sums=('e61e454b4f7759a63fd3e2cb36ab0a5162c7ac6670f378f2d109facada26a38f0c0a7528c7457cf08e794e49d383debff90a9e8a4597337cc021ec2a3ca47e0d')
conflicts=("goose-desktop-bin")
provides=("goose-desktop")

prepare() {
  cd "goose-${pkgver}"

  # Hide menu bar on Linux
  sed -i '/useContentSize: true/a\    autoHideMenuBar: process.platform === '\''linux'\'',' \
    ui/desktop/src/main.ts
}

build() {
  cd "goose-${pkgver}"

  # Build the goose CLI; the desktop UI talks ACP to this binary directly
  cargo build --release --features vulkan -p goose-cli --bin goose
  just copy-binary

  cd ui/desktop

  pnpm install

  pnpm run package
}

package() {
  cd "goose-${pkgver}"

  install -Dm755 "target/release/goose" "$pkgdir/usr/bin/goose"

  mkdir -p "$pkgdir/usr/lib/$pkgname"
  cp -r "ui/desktop/out/Goose-linux-x64/"* "$pkgdir/usr/lib/$pkgname/"

  # Provide a launcher script that respects user flags (e.g., ~/.config/goose-desktop-flags.conf for Wayland)
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/$pkgname" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
EXEC="/usr/lib/goose-desktop/Goose"
XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
FLAGS_FILE="$XDG_CONFIG_HOME/goose-desktop-flags.conf"
if [[ -f "$FLAGS_FILE" ]]; then
  GOOSE_USER_FLAGS="$(sed 's/#.*//' "$FLAGS_FILE" | tr '\n' ' ')"
fi
exec "$EXEC" "$@" ${GOOSE_USER_FLAGS:-}
EOF
  chmod 755 "$pkgdir/usr/bin/$pkgname"

  # Desktop entry: route via launcher script and set StartupWMClass for Wayland window matching
  install -Dm644 ui/desktop/forge.deb.desktop "$pkgdir/usr/share/applications/$pkgname.desktop"
  sed -i \
    -e "s|^Exec=.*|Exec=/usr/bin/$pkgname %U|" \
    -e "s|/usr/share/pixmaps/goose.png|/usr/share/pixmaps/$pkgname.png|g" \
    "$pkgdir/usr/share/applications/$pkgname.desktop"

  if ! grep -q '^StartupWMClass=' "$pkgdir/usr/share/applications/$pkgname.desktop"; then
    echo "StartupWMClass=Goose" >> "$pkgdir/usr/share/applications/$pkgname.desktop"
  else
    sed -i 's|^StartupWMClass=.*|StartupWMClass=Goose|' "$pkgdir/usr/share/applications/$pkgname.desktop"
  fi

  install -Dm644 ui/desktop/out/Goose-linux-x64/resources/images/icon.png "$pkgdir/usr/share/pixmaps/$pkgname.png"
}
