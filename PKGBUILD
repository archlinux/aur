pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5962.g8e29e77
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5962.g8e29e77-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5962.g8e29e77/opencode-desktop-git-2.6.4.dev.r5962.g8e29e77-1-x86_64.pkg.tar.zst")
sha256sums=('d36b4336697e75d7ed529aad0083957c3c7153f2aaa88f54c02604f34b602e48')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5962.g8e29e77-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
