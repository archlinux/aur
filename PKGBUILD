pkgname=opencode-git-bin
pkgver=2.5.1.r5612.ge6f68f5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5612.ge6f68f5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5612.ge6f68f5/opencode-git-2.5.1.r5612.ge6f68f5-1-x86_64.pkg.tar.zst")
sha256sums=('d7bce4e337cd5f93649b9bdf54b2d40d5a155d500bdfbf162016177804a87113')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5612.ge6f68f5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
