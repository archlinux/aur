#!/bin/sh
# shellcheck shell=bash disable=SC2034,SC2154,SC2164
# Maintainer: Aidan Timson (Timmo) <aidan@timmo.dev>
# PKGBUILD for release package (builds from tagged source)
# This is used for the AUR system-bridge package
# pkgver and source checksum are replaced by prepare-aur.sh before publication

pkgname=system-bridge
pkgver=5.36.0
epoch=2
pkgrel=1
pkgdesc="A bridge for your systems"
# mise's Node.js build links against libatomic
makedepends=('git' 'libatomic' 'mise')
source=("$pkgname-$pkgver.tar.gz::https://github.com/timmo001/system-bridge/archive/refs/tags/5.36.0.tar.gz")
sha256sums=('6e369c94fd1fa43ca61c1ae36477f06aeec578ddcf9672b1a09cfe6115326822')
conflicts=('system-bridge-git' 'system-bridge-git-debug')

arch=('x86_64')
url="https://github.com/timmo001/system-bridge"
license=('Apache-2.0')
depends=('libx11' 'libxtst' 'libxkbcommon' 'libxkbcommon-x11')
optdepends=('lm_sensors: broader temperature and fan sensor coverage'
            'nvidia-utils: NVIDIA GPU metrics via nvidia-smi'
            'pciutils: GPU model identification via lspci'
            'pipewire: name apps using the microphone or camera via pw-dump'
            'zenity: tray and desktop confirmation prompts'
            'libpulse: audio devices, controls and notification sounds via pactl and paplay'
            'alsa-utils: notification sounds via aplay'
            'bluez: Bluetooth devices and controls'
            'ddcutil: external monitor brightness and power over DDC/CI')
provides=('system-bridge')
options=('!strip')
install=system-bridge.install

build() {
  ver="$pkgver"
  ver="${ver/.beta./-beta.}"
  ver="${ver/.alpha./-alpha.}"
  ver="${ver/.rc./-rc.}"
  cd "${srcdir}/${pkgname}-${ver}"
  export MISE_DATA_DIR="${srcdir}/.mise"
  export MISE_CACHE_DIR="${srcdir}/.cache/mise"
  # Isolate from the building user's global mise config so the build only
  # installs this repo's mise.toml tools (bun, go, node) instead of their
  # entire personal toolset.
  export MISE_CONFIG_DIR="${srcdir}/.config/mise"
  # The linters and hooks in mise.toml aren't needed to build.
  # Don't resolve every tool for every platform to refresh mise.lock either
  export MISE_LOCKFILE=false
  export MISE_DISABLE_TOOLS="golangci-lint,hk,pkl,python,uv,pipx:yamllint,npm:markdownlint-cli2,actionlint,shellcheck"
  export PATH="${MISE_DATA_DIR}/shims:${PATH}"
  export STATIC_EXPORT=true
  export CGO_ENABLED=1
  mise trust -a
  mise install
  # Releases before the move to client/web keep the web client in web-client
  if [ -d client/web ]; then
    mise exec -C client/web -- bun install --frozen-lockfile
  else
    mise exec -C web-client -- bun install --frozen-lockfile
  fi
  if grep -q '^\[tasks\."build:client:web"\]$' mise.toml; then
    mise run build:client:web
  elif grep -q '^\[tasks\."build:web-client"\]$' mise.toml; then
    mise run build:web-client
  else
    mise run build_web_client
  fi
  mise exec -- go build -v -ldflags="-X 'github.com/timmo001/system-bridge/version.Version=${pkgver}'" -o "system-bridge" .
  ./system-bridge completions bash >system-bridge.bash
  ./system-bridge completions zsh >_system-bridge
  ./system-bridge completions fish >system-bridge.fish
}

package() {
  install -dm755 "$pkgdir/usr/bin"
  install -dm755 "$pkgdir/usr/share/applications"
  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/16x16/apps"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/32x32/apps"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/48x48/apps"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/128x128/apps"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/256x256/apps"
  install -dm755 "$pkgdir/usr/share/icons/hicolor/512x512/apps"
  ver="$pkgver"
  ver="${ver/.beta./-beta.}"
  ver="${ver/.alpha./-alpha.}"
  ver="${ver/.rc./-rc.}"
  cd "${srcdir}/${pkgname}-${ver}"
  install -Dm755 system-bridge "$pkgdir/usr/bin/system-bridge"
  install -Dm644 system-bridge.bash "$pkgdir/usr/share/bash-completion/completions/system-bridge"
  install -Dm644 _system-bridge "$pkgdir/usr/share/zsh/site-functions/_system-bridge"
  install -Dm644 system-bridge.fish "$pkgdir/usr/share/fish/vendor_completions.d/system-bridge.fish"
  install -Dm644 .scripts/linux/system-bridge.desktop "$pkgdir/usr/share/applications/system-bridge.desktop"
  install -Dm644 .scripts/linux/60-system-bridge-rapl.rules "$pkgdir/usr/lib/udev/rules.d/60-system-bridge-rapl.rules"
  if [ -f .scripts/linux/system-bridge.service ]; then
    install -Dm644 .scripts/linux/system-bridge.service "$pkgdir/usr/lib/systemd/user/system-bridge.service"
  fi
  install -Dm644 .resources/system-bridge-dimmed.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/system-bridge.svg"
  install -Dm644 .resources/system-bridge-dimmed-16.png "$pkgdir/usr/share/icons/hicolor/16x16/apps/system-bridge.png"
  install -Dm644 .resources/system-bridge-dimmed-32.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/system-bridge.png"
  install -Dm644 .resources/system-bridge-dimmed-48.png "$pkgdir/usr/share/icons/hicolor/48x48/apps/system-bridge.png"
  install -Dm644 .resources/system-bridge-dimmed-128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/system-bridge.png"
  install -Dm644 .resources/system-bridge-dimmed-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/system-bridge.png"
  install -Dm644 .resources/system-bridge-dimmed-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/system-bridge.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
