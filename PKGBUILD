# Maintainer: Ayush Bhat <tfeayush@gmail.com>
#
# zero, the prebuilt static binary from the GitHub release. (The AUR names
# "zero" and "zero-bin" belong to an unrelated coding agent that also
# installs /usr/bin/zero, hence the conflicts.)
#
# CI bumps and pushes it after every release (zero's .github/workflows/publish.yml).
pkgname=zero-term-bin
pkgver=0.7.9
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
sha256sums_x86_64=('445ca105c0159b5db6c302d3ba9163296b42971707f280502f179d9bf9ace343')
sha256sums_aarch64=('8d61afbc968555c2a6bf8950e37c184e2a2ee52e8b2c3189a4bc3b884d36b150')
options=('!strip' '!debug')

package() {
    install -Dm755 "zero-$pkgver-$CARCH" "$pkgdir/usr/bin/zero"
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
