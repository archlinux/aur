pkgname=opencode-git-bin
pkgver=2.5.1.r5466.gf938afa
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5466.gf938afa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5466.gf938afa/opencode-git-2.5.1.r5466.gf938afa-1-x86_64.pkg.tar.zst")
sha256sums=('9a00aaa439bc1259050d05fd6e0641f3e47d860240958c3531cbc743a106dbe4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5466.gf938afa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
