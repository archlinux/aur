pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6942.g46db28b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6942.g46db28b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6942.g46db28b/opencode-desktop-git-2.6.7.dev.r6942.g46db28b-1-x86_64.pkg.tar.zst")
sha256sums=('6511c26554c6587de82bace66df01a36ebf6a4a7223378355963c7be9aca92f6')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6942.g46db28b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
