# Maintainer: Eduard Tolosa <edu4rdshl@pm.me>

pkgname=nexus-launcher-bin
_pkgname=nexus-launcher
pkgver=0.6.4
pkgrel=1
_appimage="$_pkgname-$pkgver-x86_64.AppImage"
pkgdesc='Xbox-inspired launcher for Microsoft Store PC games on Linux, built on Xodus'
arch=(x86_64)
url='https://github.com/domsvoboda/nexus-launcher'
license=(MIT ISC CC0-1.0)
# openssl-3 and python are needed by the backend and the Proton runtimes that
# the launcher downloads
depends=(
  fontconfig
  fuse3
  gtk3
  libx11
  libxcursor
  libxi
  libxkbcommon
  libxkbcommon-x11
  openssl-3
  python
  wayland
  xdg-desktop-portal
  xdg-utils
)
makedepends=(7zip)
optdepends=(
  'org.freedesktop.secrets: keep the Xbox account signed in'
  'steam: Add to Steam integration'
  'lib32-glibc: run games with the Proton runtimes'
  'kdialog: native browser chooser on Plasma'
  'libpulse: overlay achievement sound'
  'pipewire-audio: overlay achievement sound'
  'gst-plugins-bad: Xbox party voice'
  'gst-plugins-base: Xbox party voice'
  'gst-plugins-good: Xbox party voice'
  'libnice: Xbox party voice'
)
provides=("$_pkgname")
conflicts=("$_pkgname" xodus-nexus)
replaces=(xodus-nexus-bin)
options=(!strip !debug)
install=$pkgname.install
source=(
  "$_appimage::$url/releases/download/native-v$pkgver/Nexus-x86_64.AppImage"
  org.xodusgaming.nexus.desktop
)
noextract=("$_appimage")
sha256sums=(
  '6e9b3ac063951e2a81dc6a2852d78288487b5383f5d50b3a610e99bf05f106eb'
  '95c2043dd74cc48c867c308acde9c5ab5ee8d23b3b970e813f5a625946fbc480'
)

prepare() {
  7z x -osquashfs-root "./$_appimage"
}

package() {
  # game shortcuts and the overlay hotkey only work when running from the AppImage
  install -Dm755 "$_appimage" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 -t "$pkgdir/usr/share/applications" org.xodusgaming.nexus.desktop
  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/512x512/apps" \
    squashfs-root/usr/share/icons/hicolor/512x512/apps/org.xodusgaming.nexus.png
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" squashfs-root/usr/share/licenses/nexus/*
}
