pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6885.g3faab84
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6885.g3faab84-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6885.g3faab84/opencode-desktop-git-2.6.7.dev.r6885.g3faab84-1-x86_64.pkg.tar.zst")
sha256sums=('10c292e5b85aea30107fadf0ac60460c75d4b54cb65e735ef6710e4dfb9d3999')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6885.g3faab84-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
