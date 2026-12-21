# Maintainer: Mikael Egevig <mikael at egevig dot org>
#
# The AUR package blite-bin: the static Linux build from Blite's GitHub release, unchanged. Update it with
# tools/aur_update.sh VERSION after a release is published, then copy this file and .SRCINFO to the AUR repository.

pkgname=blite-bin
pkgver=2.1.0
pkgrel=1
pkgdesc='A console text editor with the keys and behavior of BRIEF 3.1, the DOS programmer'"'"'s editor'
arch=('x86_64' 'aarch64')
url='https://github.com/archfrog/Blite'
license=('GPL-3.0-or-later')
provides=('blite')
conflicts=('blite' 'blite-git')
optdepends=('wl-clipboard: share the scrap with the clipboard on Wayland'
            'xclip: share the scrap with the clipboard on X11')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/blite-$pkgver-linux-x64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/blite-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('e146f9b979699bf34324a91a8ba6650a7cd809dea5ffd67f9227993aaa04af8a')
sha256sums_aarch64=('b85ed9afb281a1ac877dc45a004c452f7ed74baf99b7bd1df1bb7dc0a564f064')

package()
{
    # Since 2.1.0 the archive has its files at the top, with no folder around them.
    cd "$srcdir"
    install -D -m 755 blite "$pkgdir/usr/bin/blite"
    install -D -m 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    # The notices of the embedded syntax files (GNU nano's and Galen Guyer's) must come with every copy.
    install -D -m 644 LICENSE-SYNTAXES.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE-SYNTAXES.md"
    for file in README.md CHANGELOG.md LICENSE-SYNTAXES.md; do
        install -D -m 644 "$file" "$pkgdir/usr/share/doc/blite/$file"
    done
}
