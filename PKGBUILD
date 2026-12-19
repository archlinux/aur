pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6009.gaab5356
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6009.gaab5356-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6009.gaab5356/opencode-desktop-git-2.6.4.dev.r6009.gaab5356-1-x86_64.pkg.tar.zst")
sha256sums=('5b60b2234bc79fe4ca2b423f31147115523cd139c75d9eca583d76194f1b0688')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6009.gaab5356-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
