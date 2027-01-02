# Maintainer: Mikael Egevig <mikael at egevig dot org>
#
# The AUR package blite-bin: the static Linux build from Blite's GitHub release, unchanged. Update it with
# tools/aur_update.sh VERSION after a release is published, then copy this file and .SRCINFO to the AUR repository.

pkgname=blite-bin
pkgver=2.3.0
pkgrel=1
pkgdesc='A supercharged, portable BRIEF-style console editor in a single file'
arch=('x86_64' 'aarch64')
url='https://brief-editor.org'
# The home page above is not where the releases are: they are on GitHub.
_releases='https://github.com/archfrog/Blite/releases/download'
license=('GPL-3.0-or-later')
provides=('blite')
conflicts=('blite' 'blite-git')
optdepends=('wl-clipboard: share the scrap with the clipboard on Wayland'
            'xclip: share the scrap with the clipboard on X11')
options=('!strip' '!debug')
source_x86_64=("$_releases/v$pkgver/blite-$pkgver-linux-x64.tar.gz")
source_aarch64=("$_releases/v$pkgver/blite-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('16bc41d796483cca04dfd8def2c65fa32803d09104086c511c0e674b53ee2474')
sha256sums_aarch64=('ed714c47dd342ab6e319e56965ab07bbd73514d555603d035d3eada7133c7b6f')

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
