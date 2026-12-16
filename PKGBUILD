pkgname=opencode-git-bin
pkgver=2.5.1.r5773.g35325b3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5773.g35325b3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5773.g35325b3/opencode-git-2.5.1.r5773.g35325b3-1-x86_64.pkg.tar.zst")
sha256sums=('eb83bdf3f020653b3ee5560e77ece98a1720fe2bbf003400e73b4a414a87fe13')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5773.g35325b3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
