pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6169.g349fc5b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6169.g349fc5b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6169.g349fc5b/opencode-desktop-git-2.6.5.dev.r6169.g349fc5b-1-x86_64.pkg.tar.zst")
sha256sums=('c71d769d50ff840be2f12b0750a58fe4fcf4940ea177f2e5e6a277317b0b68b9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6169.g349fc5b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
