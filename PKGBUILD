# Maintainer: Tiago Correia
#
# AUR package with the static binaries of the GitHub release. scripts/aur.sh
# fills in pkgver and the checksums from the release's SHA256SUMS and writes
# .SRCINFO; see docs/RELEASE.md.
pkgname=ratclone-bin
_pkgname=ratclone
pkgver=0.1.2
pkgrel=1
pkgdesc="A keyboard-driven terminal UI for rclone (static binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/SyscallBrain/ratclone"
license=('MIT')
depends=('rclone')
optdepends=('ttf-nerd-fonts-symbols: icons (or set icons = "ascii")')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('da2edc7c931572150984248ae6d5f7e978d9ae0c13bdc51fe4d89871401df1b8')
sha256sums_aarch64=('ab69914fabb435304828de23c1fd53b9e18cc660e68d87d76e7b43a587e80fc4')

package() {
  cd "$_pkgname-$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 ratclone "$pkgdir/usr/bin/ratclone"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
