# Maintainer: George Merlocco <george at merloc dot co>

pkgname=snout-code-bin
_pkgname=snout-code
pkgver=1.0.26
pkgrel=1
# The pkgrel of the upstream Arch package this one unpacks, part of its file name.
_rel=1
pkgdesc="A native IDE for Java, Gradle, Maven and Spring (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/snoutdata/snout-code"
license=('MIT')
depends=('gcc-libs' 'glibc' 'fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb' 'wayland'
         'vulkan-icd-loader' 'libglvnd' 'hicolor-icon-theme' 'ttf-dejavu')
optdepends=('git: the Git panel and version control'
            'vulkan-driver: drawing with the GPU'
            'xdg-utils: opening links and folders'
            'zenity: folder pickers on desktops without a portal')
provides=("$_pkgname")
conflicts=("$_pkgname")
# The binaries are stripped already, and the Java runtime's are Temurin's own.
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_rel-aarch64.pkg.tar.zst")
sha256sums_x86_64=('05497c51049e0a065d3d83f86b7bfaf310cdc9681f7c9740c9ecf1f3d65daafa')
sha256sums_aarch64=('c0ca1c610e2de1043a8fcd6fa88c2e90641a14cef80855cd4b528058e5f410c2')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
