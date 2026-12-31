# Maintainer: Jahroots <jahroots972@gmail.com>
pkgname=sanderling-bin
_tag=0.1.0-preview.25
pkgver=${_tag/-/}  # 0.1.0preview.25 sorts before 0.1.0
pkgrel=1
pkgdesc='Web browser written in Rust on the Servo engine, with built-in ad blocking (preview)'
arch=('x86_64')
url='https://sanderlingbrowser.com'
_repo='https://github.com/sanderlingbrowser/sanderling'
license=('MIT AND MPL-2.0 AND (CC-BY-SA-3.0 OR GPL-3.0-or-later)')
# Most libraries are loaded with dlopen, so namcap reports them as unneeded.
depends=(
  'ca-certificates'
  'dbus'
  'ffmpeg'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'xdg-utils'
)
optdepends=(
  'cups: printing'
  'vulkan-driver: WebGL'
  'xdg-desktop-portal: desktop integration'
)
provides=('sanderling')
conflicts=('sanderling')
options=('!strip' '!debug')
source=("$_repo/releases/download/v$_tag/sanderling-$_tag-linux-x64.tar.xz")
sha256sums=('caf26c3413da9a7a10f5637a0e47ad2d321b7e9c5ee84053a7aefe9c574f4f7e')

package() {
  cd "sanderling-$_tag-linux-x64"

  # The program looks for lists/ next to its executable.
  install -Dm755 sanderling -t "$pkgdir/usr/lib/sanderling/"
  install -Dm644 lists/* -t "$pkgdir/usr/lib/sanderling/lists/"
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/sanderling/sanderling "$pkgdir/usr/bin/sanderling"

  cp -r --no-preserve=ownership share "$pkgdir/usr/share"

  install -Dm644 LICENSE.txt THIRD-PARTY-LICENSES.txt SOURCE.txt \
    -t "$pkgdir/usr/share/licenses/$pkgname/"
}
