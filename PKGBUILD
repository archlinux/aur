pkgname=opencode-git-bin
pkgver=2.5.1.r5620.g2892806
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5620.g2892806-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5620.g2892806/opencode-git-2.5.1.r5620.g2892806-1-x86_64.pkg.tar.zst")
sha256sums=('5e39386d1e8bcf5e6e46e2a812fb5ea4115d3e531c670e36241b463bee9fc4ca')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5620.g2892806-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
