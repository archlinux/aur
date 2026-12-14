# Maintainer: thismixer <thismixer@users.noreply.github.com>
# SPDX-License-Identifier: MIT
pkgname=micmute
pkgver=0.3.0
pkgrel=1
pkgdesc='Microphone mute and push-to-talk for GNOME, Plasma, X11 and Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/thismixer/MicMute'
license=('MIT')
depends=('libpulse' 'gjs' 'gtk4' 'webkitgtk-6.0')
makedepends=('go>=1.23')
optdepends=('gnome-shell>=45: top bar indicator and global shortcuts'
            'xdg-desktop-portal: Wayland keyboard shortcuts'
            'xdg-desktop-portal-kde: Plasma Wayland shortcut backend'
            'pipewire-pulse: PulseAudio-compatible server for PipeWire')
source=("$url/releases/download/v$pkgver/MicMute-$pkgver.tar.gz")
sha256sums=('cca24018837e687fb949d4b70ccc78e185a99dbf96b9352ebbc28c5079f2900b')

build() {
  cd "MicMute-$pkgver"
  export CGO_ENABLED=0
  export GOTOOLCHAIN=local
  go build -mod=vendor -buildvcs=false -trimpath -buildmode=pie -ldflags="-s -w" -o micmute .
}

check() {
  cd "MicMute-$pkgver"
  export GOTOOLCHAIN=local
  CGO_ENABLED=0 go test -mod=vendor ./...
  ./micmute version
}

package() {
  cd "MicMute-$pkgver"
  local extdir="$pkgdir/usr/share/gnome-shell/extensions/micmute@io.micmute.desktop"
  install -Dm755 micmute "$pkgdir/usr/bin/micmute"
  install -Dm644 packaging/arch/io.micmute.MicMute.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 packaging/micmute.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.micmute.MicMute.svg"
  install -Dm644 packaging/gnome/{extension.js,metadata.json} -t "$extdir"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE THIRD_PARTY_NOTICES -t "$pkgdir/usr/share/licenses/$pkgname"
}
