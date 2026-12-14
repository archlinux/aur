# Maintainer: thismixer <thismixer@users.noreply.github.com>
# SPDX-License-Identifier: MIT
pkgname=micmute
pkgver=0.1.0
pkgrel=1
pkgdesc='Microphone mute and push-to-talk with a GNOME Shell indicator and a CLI'
arch=('x86_64')
url='https://github.com/thismixer/MicMute'
license=('MIT')
depends=('libpulse' 'gjs' 'gtk4' 'webkitgtk-6.0')
makedepends=('go>=1.23')
checkdepends=('nodejs')
optdepends=('gnome-shell>=48: top bar indicator and global shortcuts'
            'pipewire-pulse: PulseAudio-compatible server for PipeWire')
source=("$url/releases/download/v$pkgver/MicMute-$pkgver.tar.gz")
sha256sums=('4518062581bde2cccdff6530f7488ddaeeab290b9410133045032ebeaf231e1e')

build() {
  cd "MicMute-$pkgver"
  export CGO_ENABLED=0
  export GOTOOLCHAIN=local
  go build -mod=readonly -buildvcs=false -trimpath -buildmode=pie -ldflags="-s -w" -o micmute .
}

check() {
  cd "MicMute-$pkgver"
  export GOTOOLCHAIN=local
  CGO_ENABLED=0 go test -mod=readonly ./...
  node --check ui/app.js
  node --check ui/gtk.js
  node packaging/gnome/extension.test.mjs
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
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
