pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5820.g59251eb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5820.g59251eb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5820.g59251eb/opencode-desktop-git-2.6.4.dev.r5820.g59251eb-1-x86_64.pkg.tar.zst")
sha256sums=('a2ddb885a94061aaa76f3e0d671b123fed8cb19662629ae59afeede3fc7ed950')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5820.g59251eb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
