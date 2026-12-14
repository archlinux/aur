pkgname=opencode-git-bin
pkgver=2.5.1.r5528.ge187cd4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5528.ge187cd4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5528.ge187cd4/opencode-git-2.5.1.r5528.ge187cd4-1-x86_64.pkg.tar.zst")
sha256sums=('3e30713d0451290a7f0a86a5c2c1556cffd11bbee56be44e1bca283fb72b8ed9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5528.ge187cd4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
