pkgname=opencode-git-bin
pkgver=2.5.1.r5753.g487a556
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5753.g487a556-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5753.g487a556/opencode-git-2.5.1.r5753.g487a556-1-x86_64.pkg.tar.zst")
sha256sums=('eb462904bac2b9b73d018613329c3010be2f854552ee2a23c0ef8833e91432b4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5753.g487a556-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
