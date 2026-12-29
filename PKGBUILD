pkgname=opencode-git-bin
pkgver=2.6.7.r690.gb28e98c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r690.gb28e98c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r690.gb28e98c/opencode-git-2.6.7.r690.gb28e98c-1-x86_64.pkg.tar.zst")
sha256sums=('f71332e1c68bd4b3488f12ff3c735bacc1d4508de4300a8eeb04f3e7df5673d0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r690.gb28e98c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
