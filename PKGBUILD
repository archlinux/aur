# Maintainer: nyrda <nyrda@keymasq.tools>

# Scuffle from its release AppImage, extracted under /opt/scuffle so it needs no FUSE,
# no mingw build and no multilib umu-launcher. pacman owns updates, and /usr/bin/scuffle
# sets SCUFFLE_EXEC so shortcuts and autostart point back to it.
# The CI of github.com/nyrda/scuffle publishes this file from packaging/aur. It sets pkgver
# to the release, sha256sums to its files, and pkgrel.

pkgname=scuffle-bin
pkgver=0.3.2
pkgrel=1
pkgdesc='Install, update and launch the public World of Warcraft clients without Battle.net, prebuilt'
arch=(x86_64)
url='https://github.com/nyrda/scuffle'
license=(MIT)
depends=(
  alsa-lib
  ca-certificates
  dbus
  expat
  fontconfig
  gcc-libs
  glib2
  glibc
  libglvnd
  libxcb
  libxcomposite
  libxdamage
  libxfixes
  libxkbcommon
  libxkbcommon-x11
  libxkbfile
  libxrandr
  libxtst
  mesa
  nspr
  nss
  systemd-libs
  util-linux
  vulkan-driver
  vulkan-icd-loader
  wayland
  zstd
)
optdepends=(
  'gamemode: GameMode support'
  'gamescope: Gamescope wrapper'
  'mangohud: MangoHud overlay'
  'steam: Proton builds and Steam shortcuts'
)
provides=("scuffle=$pkgver")
conflicts=(scuffle)
options=(!debug !strip)
noextract=("Scuffle-$pkgver-x86_64.AppImage")
source=(
  "Scuffle-$pkgver-x86_64.AppImage::$url/releases/download/v$pkgver/Scuffle-$pkgver-x86_64.AppImage"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/nyrda/scuffle/v$pkgver/LICENSE"
)
sha256sums=('ec47e1f8fdd5d0cb8444e736d3f0b5ee100d3bda595256a64618eb85d18c0057'
            '0b338958047a8d42649c764ea82411c99c366b5d935c90f2465732afef950156')

prepare() {
  chmod +x "Scuffle-$pkgver-x86_64.AppImage"
  rm -rf squashfs-root
  "./Scuffle-$pkgver-x86_64.AppImage" --appimage-extract > /dev/null
}

package() {
  install -dm755 "$pkgdir/opt/scuffle"
  cp -a squashfs-root/. "$pkgdir/opt/scuffle/"
  chmod -R a+rX "$pkgdir/opt/scuffle"
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/scuffle" <<'EOF'
#!/bin/sh
unset APPIMAGE
export SCUFFLE_EXEC=/usr/bin/scuffle
exec /opt/scuffle/AppRun "$@"
EOF
  sed 's|^Exec=scuffle$|Exec=/usr/bin/scuffle|' squashfs-root/usr/share/applications/scuffle.desktop |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/scuffle.desktop"
  install -Dm644 squashfs-root/usr/share/icons/hicolor/scalable/apps/scuffle.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/scuffle.svg"
  for size in 16 22 24; do
    install -Dm644 "squashfs-root/usr/share/icons/hicolor/${size}x${size}/apps/scuffle.svg" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/scuffle.svg"
  done
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
