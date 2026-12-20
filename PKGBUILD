# Maintainer: Christian Clare
#
# Template for the AUR ptui-bin package (AUR repository: ptui).
# The release workflow (.github/workflows/release.yml, job "aur") fills in
# pkgver and sha256sums from the CI-built release asset, regenerates .SRCINFO
# and pushes both to ssh://aur@aur.archlinux.org/ptui.git. Edit packaging here,
# not in the AUR repository: the next release overwrites it.
#
# The source tarball is the Linux asset the workflow publishes. It carries the
# binary plus every file installed below (see "Package" in release.yml).

pkgbase=ptui
pkgname=ptui-bin
pkgver=2.9.0
pkgrel=1
pkgdesc="Picture TUI - terminal image viewer with a file browser and live previews"
url="https://github.com/narbs/ptui"
license=("MIT")
arch=("x86_64")
provides=("ptui")
conflicts=("ptui")
depends=("chafa" "imagemagick" "jp2a")
source=("https://github.com/narbs/ptui/releases/download/v$pkgver/ptui-$pkgver-x86_64.tar.gz")
sha256sums=("d56b7499ef6642de9e4a01d869e92806248747a3ef715ffbf306a58eea32a9fb")

package() {
    install -Dm755 ptui -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/ptui/LICENSE"
    install -Dm644 "README.md" "$pkgdir/usr/share/doc/ptui/README.md"
    install -Dm644 "NEWS.md" "$pkgdir/usr/share/doc/ptui/NEWS.md"
    install -Dm644 "CHANGELOG.md" "$pkgdir/usr/share/doc/ptui/CHANGELOG.md"
    install -Dm644 "docs/example.config.ptui.json" "$pkgdir/usr/share/doc/ptui/example.config.ptui.json"
}
