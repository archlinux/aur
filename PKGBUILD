pkgname=opencode-git-bin
pkgver=2.6.7.r467.ge35c4f7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r467.ge35c4f7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r467.ge35c4f7/opencode-git-2.6.7.r467.ge35c4f7-1-x86_64.pkg.tar.zst")
sha256sums=('817347417cdd5f9b1f6a1a60d6f2afc0027702dc3fa9ce4d891bbfe6aaae60d0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r467.ge35c4f7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
