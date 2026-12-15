pkgname=opencode-git-bin
pkgver=2.5.1.r5735.gb38527e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5735.gb38527e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5735.gb38527e/opencode-git-2.5.1.r5735.gb38527e-1-x86_64.pkg.tar.zst")
sha256sums=('699c25cc11eba73d22ba55b9e1912e60753e0b771504a618fec708336af5795d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5735.gb38527e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
