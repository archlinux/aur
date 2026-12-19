pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6018.g08e90ed
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6018.g08e90ed-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6018.g08e90ed/opencode-desktop-git-2.6.4.dev.r6018.g08e90ed-1-x86_64.pkg.tar.zst")
sha256sums=('05200e035524f4b8b7e8336e4be5e5c82e87eec88a74af2a62e4eac4e52acda9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6018.g08e90ed-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
