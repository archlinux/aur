# Maintainer: mruiz42 <42258072+mruiz42 at users dot noreply dot github dot com>

pkgname=nvrlink-bin
_pkgname=nvrlink
pkgver=0.5.1
pkgrel=1
pkgdesc='Desktop client for Reolink-compatible NVRs: live view, playback and alerts (not affiliated with Reolink)'
arch=('x86_64')
url='https://github.com/mruiz42/nvrlink'
license=('AGPL-3.0-or-later')
depends=(
  'glibc' 'gcc-libs'
  'alsa-lib'                      # alert chime
  'libva'                         # bundled FFmpeg's VA-API support
  'libxkbcommon' 'wayland'        # windowing (loaded at runtime)
  'libx11' 'libxcursor' 'libxi'   # windowing on X11
  'vulkan-icd-loader' 'libglvnd'  # rendering (Vulkan, or OpenGL/EGL fallback)
)
optdepends=(
  'libva-mesa-driver: hardware decoding on AMD'
  'intel-media-driver: hardware decoding on Intel'
  'libva-nvidia-driver: hardware decoding on NVIDIA'
  'gnome-keyring: remember the password (any Secret Service provider works, e.g. KWallet)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz"
        "$_pkgname.desktop")
sha256sums=('544ae6e1b7d6d05a7b5fa563b98a0ccffa38acdf1bf8a62b5e9551681f4b3694'
            '73eab597f824af658b0651c755fee8eebd1d31e6e9d3672ce4f046f364f3a9e5')

package() {
  cd "$_pkgname-$pkgver-linux-x86_64"

  # Binary and its bundled FFmpeg stay together: it finds lib/ through RUNPATH $ORIGIN/lib.
  install -Dm755 "$_pkgname" "$pkgdir/opt/$_pkgname/$_pkgname"
  install -dm755 "$pkgdir/opt/$_pkgname/lib"
  cp -P lib/*.so* "$pkgdir/opt/$_pkgname/lib/"
  install -dm755 "$pkgdir/usr/bin"
  ln -s "/opt/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE.md "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md CHANGELOG.md
  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
}
