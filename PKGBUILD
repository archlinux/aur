pkgname=opencode-git-bin
pkgver=2.6.4.r41.g2552aaa
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r41.g2552aaa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r41.g2552aaa/opencode-git-2.6.4.r41.g2552aaa-1-x86_64.pkg.tar.zst")
sha256sums=('f21a83a28369aebf287710765cef575c7a9c6332ca26249a9fbaabef3a7189d6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r41.g2552aaa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
