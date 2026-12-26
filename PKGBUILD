# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=glint-viewer-bin
pkgver=1.4.0
pkgrel=1
pkgdesc='Minimal, fast image viewer with SVG support (prebuilt)'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/glint'
license=('GPL-3.0-or-later')
# Most of these are loaded at runtime, so ldd and namcap do not see them.
depends=('fontconfig' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'wayland')
optdepends=('ttf-font: text in SVG images'
            'libheif: AVIF and HEIC images')
provides=("glint-viewer=$pkgver")
# The AUR package "glint" is another program that also installs /usr/bin/glint.
conflicts=('glint-viewer' 'glint')
options=('!strip' '!debug')
_dir="glint-$pkgver-x86_64-linux"
source=("$url/releases/download/v$pkgver/$_dir.tar.gz")
sha256sums=('c907a06dca73ba029e74a67bf43a28cb70b43ab3b9bb5febbae15d0e8f8034bc')

package() {
  cd "$_dir"
  install -Dm755 glint "$pkgdir/usr/bin/glint"
  install -Dm644 glint.desktop "$pkgdir/usr/share/applications/glint.desktop"
  install -Dm644 LICENSE-usvg "$pkgdir/usr/share/licenses/$pkgname/LICENSE-usvg"
}
