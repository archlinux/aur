# Maintainer: mruiz42 <42258072+mruiz42 at users dot noreply dot github dot com>

pkgname=nvrlink-bin
_pkgname=nvrlink
pkgver=0.6.0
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
  'xdg-desktop-portal: the "Load model file…" dialog for AI labels (plus a backend, e.g. xdg-desktop-portal-gtk or -kde)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz"
        "$_pkgname.desktop")
sha256sums=('8dbce2483d756d381fcf9150dc9cbd6beee2da9ac29f4e9a7e4c19135c717753'
            'e3c3478a0862c9f40af647a234b7ce443e386082b2eb5ee4fc128b09d40df8f6')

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
  # Shipped in the release archive by ci/package.sh (icons/<size>.png). Archives from
  # before the icon have no icons/: skip it, and the menu entry goes without one.
  if [[ -d icons ]]; then
    for s in 32 48 128 256; do
      install -Dm644 "icons/$s.png" \
        "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/$_pkgname.png"
    done
  fi
}
