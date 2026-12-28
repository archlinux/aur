pkgname=opencode-git-bin
pkgver=2.6.7.r647.g8b67592
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r647.g8b67592-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r647.g8b67592/opencode-git-2.6.7.r647.g8b67592-1-x86_64.pkg.tar.zst")
sha256sums=('2bb8f1fc7670765dbeaa307b504be74603122ccadef4086111221f327a75d7b4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r647.g8b67592-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
