# Maintainer: Axel H. <noirbizarre@gmail.com>
#
# Prebuilt binary package. `0.1.0` and the `@SHA256_*@` placeholders are
# substituted by .github/workflows/aur.yaml from the published release
# assets, and the result is pushed to the AUR. Edit this template, never the
# PKGBUILD in the AUR repository: that one is regenerated at every release.

pkgname=gtk-prompt-kit-bin
_pkgname=gtk-prompt-kit
pkgver=0.1.0
pkgrel=1
pkgdesc="GTK4/Libadwaita prompts for Linux desktops (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/noirbizarre/gtk-prompt-kit"
license=('MIT')

provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")

# !strip because the release profile already sets `strip = true`, and !debug
# for the same reason: there is no debug data left to split into a -debug
# package, so building one would produce an empty package and a namcap
# warning.
options=('!strip' '!debug')

# The `gnu` asset, not `musl`: an AUR package targets Arch's own glibc.
# This project tags without a `v` prefix, so the tag is `$pkgver` as-is.
#
# The release asset is the raw executable itself, not an archive — makepkg
# leaves an unrecognised extension alone rather than trying to extract it, so
# these name it plainly and `package()` installs it directly.
source_x86_64=("gtk-prompt-kit-$pkgver-x86_64::$url/releases/download/$pkgver/gtk-prompt-kit_${pkgver}_linux-amd64")
sha256sums_x86_64=('b22f96bcb0538b5fffbe9d9ecc456915603bcd7e6463a4723552496ad263e27a')
source_aarch64=("gtk-prompt-kit-$pkgver-aarch64::$url/releases/download/$pkgver/gtk-prompt-kit_${pkgver}_linux-arm64")
sha256sums_aarch64=('06bfe66ab4e69a246c89022a37014e8253af46cf43ab257b39767d706f4e45ae')

# Fetched separately: the raw binary asset carries no licence file, and MIT
# is not one of the licences Arch keeps in /usr/share/licenses/common.
source=("LICENSE-$pkgver::$url/raw/$pkgver/LICENSE")
sha256sums=('579ef5ffa922ce743ad6dd7ec4538389c7f66a2b945b7d6284e5b3ec04da156e')

package() {
	install -Dm755 "$srcdir/gtk-prompt-kit-$pkgver-$CARCH" "$pkgdir/usr/bin/gtk-prompt-kit"
	install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# --- project-specific ---------------------------------------------------
#
# The packages that own the shared libraries the binary links to directly
# (`readelf -d`). Without them, the installed binary does not start on a system
# that lacks GTK, Libadwaita or Polkit.
depends=('glib2' 'glibc' 'gtk4' 'libadwaita' 'libgcc' 'pango' 'polkit')
