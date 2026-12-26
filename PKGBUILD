# Maintainer: Lukas Klingsbo <spydon@users.noreply.github.com>
#
# This is the template that the release workflow fills in and pushes to
# https://aur.archlinux.org/packages/open-video-enhancer-bin; edit it here.

pkgname=open-video-enhancer-bin
_pkgname=open-video-enhancer
pkgver=1.15.0
pkgrel=1
pkgdesc='Enhance old film, VHS and DV movies while keeping their original character'
arch=('x86_64')
url='https://openvideoenhancer.org'
license=('MIT')
depends=('glibc' 'gcc-libs' 'gtk3' 'libglvnd' 'vulkan-icd-loader')
provides=("$_pkgname")
conflicts=("$_pkgname")
# Stripping breaks the Flutter AOT snapshot and the bundled tools.
options=('!strip' '!debug')
_archive="Open-Video-Enhancer-${pkgver%%+*}-linux-x64.tar.gz"
source=("$_archive::https://github.com/spydon/open_video_enhancer/releases/download/v${pkgver//+/%2B}/$_archive"
        'LICENSE')
sha256sums=('9ca7f7889c602f0f07265f931794a76acf29ecf992e390f1fe935db295ee93d2'
            '7e2b8ef58f4a710f8956bea86a0964b572553d22d922ba34227d7f6b21ca173c')

package() {
  install -d "$pkgdir/opt" "$pkgdir/usr/bin"
  cp -r --preserve=mode "$srcdir/$_pkgname" "$pkgdir/opt/$_pkgname"
  mv "$pkgdir/opt/$_pkgname/share" "$pkgdir/usr/share"
  ln -s "/opt/$_pkgname/open_video_enhancer" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
