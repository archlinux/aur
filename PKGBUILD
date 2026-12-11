# Maintainer: George Merlocco <george at merloc dot co>

pkgname=snout-code-bin
_pkgname=snout-code
pkgver=1.0.25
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
sha256sums_x86_64=('277f46270dd95d5efb855d659c622ed6959fbbfbb9074de073674796422e1f12')
sha256sums_aarch64=('4193aed56e809908ff161b192952c451671db7b6209fdc4183535270b3af453c')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
