pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4756.g9f6f5a5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4756.g9f6f5a5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4756.g9f6f5a5/opencode-rune-git-0.0.0.dev.r4756.g9f6f5a5-1-x86_64.pkg.tar.zst")
sha256sums=('9f93f1abac3d6bf72c3407f53c601846c84ccba7d11842d76cd0d225b35fdee9')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4756.g9f6f5a5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
