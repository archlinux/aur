pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5775.gacd3edb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5775.gacd3edb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5775.gacd3edb/opencode-desktop-git-2.6.4.dev.r5775.gacd3edb-1-x86_64.pkg.tar.zst")
sha256sums=('536a1715084f81274affe1ae726310bf1b7ef3f965ee242c89942b20fb0edc8f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5775.gacd3edb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
