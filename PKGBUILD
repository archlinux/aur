# Maintainer: Ayush Bhat <tfeayush@gmail.com>
#
# zero, the prebuilt static binary from the GitHub release. (The AUR names
# "zero" and "zero-bin" belong to an unrelated coding agent that also
# installs /usr/bin/zero, hence the conflicts.)
#
# A new release: bump pkgver, then `updpkgsums && makepkg --printsrcinfo > .SRCINFO`.
pkgname=zero-term-bin
pkgver=0.4.2
pkgrel=1
pkgdesc='Terminal tabs that survive, with your terminal'\''s own scrollback (a tmux alternative)'
arch=('x86_64' 'aarch64')
url='https://github.com/1ay1/zero'
license=('MIT')
provides=('zero-term')
conflicts=('zero' 'zero-bin' 'zero-term')
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/1ay1/zero/v$pkgver/LICENSE")
source_x86_64=("zero-$pkgver-x86_64::https://github.com/1ay1/zero/releases/download/v$pkgver/zero-linux-x86_64")
source_aarch64=("zero-$pkgver-aarch64::https://github.com/1ay1/zero/releases/download/v$pkgver/zero-linux-aarch64")
sha256sums=('cfae02110e712488faf7ff7b2cb1f95131452887d7ed3fb784b51646d7c6b7d5')
sha256sums_x86_64=('016ee7c0d9eb04c09eea8b20f476990c4e72de5f14d086835ffbef4588475956')
sha256sums_aarch64=('3b6c0ee7bc41542acff4f23bf4796308296add38bf85e9bb406b242d07ad2769')
options=('!strip' '!debug')

package() {
    install -Dm755 "zero-$pkgver-$CARCH" "$pkgdir/usr/bin/zero"
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
