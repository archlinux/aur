# Maintainer: Ayush Bhat <tfeayush@gmail.com>
#
# zero, the prebuilt static binary from the GitHub release. (The AUR names
# "zero" and "zero-bin" belong to an unrelated coding agent that also
# installs /usr/bin/zero, hence the conflicts.)
#
# CI bumps and pushes it after every release (zero's .github/workflows/publish.yml).
pkgname=zero-term-bin
pkgver=0.7.6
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
sha256sums_x86_64=('0f5a7369ff682360d641d316596037658e3bd3e150c348846c611192129869bd')
sha256sums_aarch64=('121d8fd4cdb9ba7cc02784490c0a5542e653e0336c091a39855daeb6835857fe')
options=('!strip' '!debug')

package() {
    install -Dm755 "zero-$pkgver-$CARCH" "$pkgdir/usr/bin/zero"
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
