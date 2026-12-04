# Maintainer: mruiz42 <42258072+mruiz42 at users dot noreply dot github dot com>

pkgname=tvtunerlink-bin
_pkgname=tvtunerlink
pkgver=0.2.0
pkgrel=1
pkgdesc='Watch live TV from an HDHomeRun network tuner (unofficial; not affiliated with SiliconDust)'
arch=('x86_64')
url='https://github.com/mruiz42/tvtunerlink'
license=('AGPL-3.0-or-later')
depends=(
  'glibc' 'gcc-libs'
  'alsa-lib'                      # sound
  'libva'                         # bundled FFmpeg's VA-API support
  'libxkbcommon' 'wayland'        # windowing (loaded at runtime)
  'libx11' 'libxcursor' 'libxi'   # windowing on X11
  'vulkan-icd-loader' 'libglvnd'  # rendering (Vulkan, or OpenGL/EGL fallback)
)
optdepends=(
  'libva-mesa-driver: hardware video decoding on AMD'
  'intel-media-driver: hardware video decoding on Intel'
  'libva-nvidia-driver: hardware video decoding on NVIDIA'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz"
        "$_pkgname.desktop"
        "$_pkgname.png")
# The first checksum is a placeholder until the release exists: update-bin.sh writes the
# real one from the release's .sha256 file.
sha256sums=('c86a2f66a7f68c68d3225c7ad8668863ed26c33279d235fdc5fade808201fc97'
            'eec6f3b2cde3f5d983db6c9e058abb9b4163315da3b89ae3f3993b8e6c4a5b00'
            'a79c2558fd3351b65af0cecee6cf749637a3233cbf0108a2dcf094194fae44ca')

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
  install -Dm644 "$srcdir/$_pkgname.png" "$pkgdir/usr/share/pixmaps/$_pkgname.png"
}
