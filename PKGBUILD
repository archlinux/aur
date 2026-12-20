pkgname=opencode-git-bin
pkgver=2.6.6.r200.g24a2942
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r200.g24a2942-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r200.g24a2942/opencode-git-2.6.6.r200.g24a2942-1-x86_64.pkg.tar.zst")
sha256sums=('15bc08854e2f5a9b8416c4532131eafbf1b3c199be1c07f2deb9ce4ddb0a40ab')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r200.g24a2942-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
