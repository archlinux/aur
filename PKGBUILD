pkgname=opencode-git-bin
pkgver=2.6.7.r396.gc8d80aa
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r396.gc8d80aa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r396.gc8d80aa/opencode-git-2.6.7.r396.gc8d80aa-1-x86_64.pkg.tar.zst")
sha256sums=('472646582beb669ea8fd643b31294e5fb64e6e6c7794477a88ee21c7ae854b7c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r396.gc8d80aa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
