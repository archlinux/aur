pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5131.g216c0dd
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5131.g216c0dd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5131.g216c0dd/opencode-desktop-git-0.0.0.dev.r5131.g216c0dd-1-x86_64.pkg.tar.zst")
sha256sums=('5a3eff44e38efb57b9ac0f89f4f75e6b61ea67f18c8fed215c7e0831e41df482')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5131.g216c0dd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
