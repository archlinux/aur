# Maintainer: kryptic.sh <hello at kryptic dot sh>
#
# Auto-generated. Source: https://github.com/kryptic-sh/grft
# Edits made directly to the AUR repo will be overwritten on the next
# release. To change this PKGBUILD, edit `pkg/aur/PKGBUILD-bin.in` in
# the upstream repo and let `.github/workflows/ci.yml` republish.
#
# grft can be installed as `git`, but this package installs it only as
# `grft`, so it never replaces or shadows the git package's `git`.
pkgname=grft-bin
_pkgname=grft
pkgver=0.1.1
pkgrel=1
pkgdesc="Git-compatible command line built on the grft libraries (binary release)"
arch=('x86_64' 'aarch64')
url="https://github.com/kryptic-sh/grft"
license=('MIT')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
install=grft-bin.install

source_x86_64=("grft-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/kryptic-sh/grft/releases/download/v${pkgver}/grft-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("grft-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz::https://github.com/kryptic-sh/grft/releases/download/v${pkgver}/grft-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('ac1fca8fcc9243e50b32d13db642faa761c916544de73efedd84e8f2f5a0d2f6')
sha256sums_aarch64=('0e70c598a320aac903703217b09dabba2a634c7e2928388c05c23734221f0202')

package() {
    install -Dm755 "$srcdir/grft" "$pkgdir/usr/bin/grft"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
