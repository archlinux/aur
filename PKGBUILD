# Maintainer: Mikael Egevig <mikael at egevig dot org>
#
# The AUR package blite-bin: the static Linux build from Blite's GitHub release, unchanged. Update it with
# tools/aur_update.sh VERSION after a release is published, then copy this file and .SRCINFO to the AUR repository.

pkgname=blite-bin
pkgver=2.2.1
pkgrel=1
pkgdesc='A console text editor with the keys and behavior of BRIEF 3.1, the DOS programmer'"'"'s editor'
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
sha256sums_x86_64=('591ed22e04d7fb2b6efef357b1d7dd61c3bf4ecd571821410c9e08c36cae5711')
sha256sums_aarch64=('a60c20617c3f566089f9778ab3b5e211ed3bac7b8e5b6ee11a1f8f9f157dc528')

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
