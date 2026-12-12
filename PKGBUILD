# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: MapleProjects <eportillo898v2@gmail.com>

_name=animaple
pkgname="${_name}-git"
epoch=1
pkgver=2.1.5.r0.gafcca6e
pkgrel=1
pkgdesc="Anime streaming app — Flutter cross-platform client"
arch=('x86_64')
url="https://github.com/MapleProjects/AniMaple"
license=('MIT')
depends=('gtk3' 'mpv' 'xdg-utils')
makedepends=('git' 'fvm' 'cmake' 'ninja' 'clang' 'pkg-config')
provides=('animaple')
conflicts=('animaple')

source=('git+https://github.com/MapleProjects/AniMaple.git')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/AniMaple"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/AniMaple"

  # Get the Dart version:
  #   yq -r '.environment.sdk' pubspec.yaml | tr -d '^'
  #
  # Current Dart version: ^3.10.0

  local flutter_ver="3.38.10"
  fvm install "$flutter_ver"
  fvm use "$flutter_ver"
}

build() {
  cd "$srcdir/AniMaple"
  fvm flutter build linux --release
}

package() {
  cd "$srcdir/AniMaple"

  # Install the entire Flutter bundle
  local bundle="build/linux/x64/release/bundle"
  install -dm755 "$pkgdir/usr/lib/${_name}"
  cp -r "$bundle/"* "$pkgdir/usr/lib/${_name}/"
  
  # Wrapper script
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/${_name}" << 'WRAP'
#!/bin/sh
exec /usr/lib/animaple/animaple "$@"
WRAP

  # Desktop entry
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/${_name}.desktop" << 'DESKTOP'
[Desktop Entry]
Name=AniMaple
Comment=Anime streaming app
Exec=animaple
Icon=animaple
Terminal=false
Type=Application
Categories=AudioVideo;Video;TV;
DESKTOP

  # Icon (pixmaps + hicolor theme)
  install -Dm644 assets/icon.png "$pkgdir/usr/share/pixmaps/${_name}.png"
  for size in 48 64 128 256 512; do
    install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/${_name}.png"
  done

  # License (if exists)
  [ -f LICENSE ] && install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE" || true
}

