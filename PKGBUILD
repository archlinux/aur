pkgname=opencode-git-bin
pkgver=2.6.3.r232.ge19c214
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r232.ge19c214-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r232.ge19c214/opencode-git-2.6.3.r232.ge19c214-1-x86_64.pkg.tar.zst")
sha256sums=('783ca3b50cfaeab87602e26b39aeed3c8d00e86179dcf06ec386cbf442bd080b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r232.ge19c214-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
