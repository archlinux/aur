pkgname=opencode-git-bin
pkgver=2.5.1.r5545.gf3fc5c1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5545.gf3fc5c1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5545.gf3fc5c1/opencode-git-2.5.1.r5545.gf3fc5c1-1-x86_64.pkg.tar.zst")
sha256sums=('5a4a964e83d5937d273e1138618a4d6ecfe28b3ee534a994d905c074ca4da56a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5545.gf3fc5c1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
