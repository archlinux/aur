pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7002.g8b40923
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7002.g8b40923-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7002.g8b40923/opencode-desktop-git-2.6.7.dev.r7002.g8b40923-1-x86_64.pkg.tar.zst")
sha256sums=('ba339e995ab77fc1712aec9a099635869eb3214709a743474d96c369e21d4841')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7002.g8b40923-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
