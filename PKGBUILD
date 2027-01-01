# Maintainer: Axel Haustant
#
# Prebuilt binary package. `0.7.0` and the `@SHA256_*@` placeholders are
# substituted by .github/workflows/aur.yaml from the published release
# assets, and the result is pushed to the AUR. Edit this template, never the
# PKGBUILD in the AUR repository: that one is regenerated at every release.

pkgname=choisir-bin
_pkgname=choisir
pkgver=0.7.0
pkgrel=1
pkgdesc="A toolkit for interactive terminal choices, built on Dialoguer. (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/noirbizarre/choisir"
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
# The release archive, not the raw executable: it carries the man pages,
# completions and service unit the bare binary cannot. makepkg extracts it into
# `$srcdir/<crate>-$pkgver-<asset>/`, laid out as a prefix.
source_x86_64=("choisir-$pkgver-x86_64.tar.gz::$url/releases/download/$pkgver/choisir_${pkgver}_linux-amd64.tar.gz")
sha256sums_x86_64=('e2d68dffcb96e821984096a599b26d7171d3880c6e85f8e055809bdaa5d33fa1')
source_aarch64=("choisir-$pkgver-aarch64.tar.gz::$url/releases/download/$pkgver/choisir_${pkgver}_linux-arm64.tar.gz")
sha256sums_aarch64=('1d86c1a69bc180ea61e9760f347380c32142ad247f2da2deaae3ed54c198a141')

package() {
	case "$CARCH" in
		x86_64) _asset=linux-amd64 ;;
		aarch64) _asset=linux-arm64 ;;
	esac
	cd "$srcdir/choisir-$pkgver-$_asset"

	install -Dm755 bin/choisir "$pkgdir/usr/bin/choisir"
	# The rest of the archive is already laid out as `/usr`: man pages,
	# completions and the service unit land where they belong, and only what
	# the project actually ships is there to copy.
	[ -d share ] && cp -a share "$pkgdir/usr/"
	[ -d lib ] && cp -a lib "$pkgdir/usr/"
	# MIT is not one of the licences Arch keeps in /usr/share/licenses/common.
	install -Dm644 share/doc/choisir/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# --- project-specific ---------------------------------------------------
#
# `depends=(...)` belongs here once `namcap` on a built package says what the
# binary actually links: a vendored dependency needs nothing declared, a
# dynamically linked one (a system OpenSSL, for example) does.

# The `gnu` executable links these two dynamically. Without them, namcap fails the AUR workflow.
depends=('glibc' 'libgcc')
