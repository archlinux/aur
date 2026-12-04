# Maintainer: Josef Andersson <josefandersson@tuta.io>
#
# Installs the prebuilt bundle from a published release, with no build step. The from-source
# package is the PKGBUILD at the repo root; this one exists so Arch users get updates
# through pacman without rebuilding electron.
#
# pkgver and both hashes are rewritten by packaging/ci-arch-prepare.sh, so all three stay
# placeholders here. This file is never built as committed, only after CI has filled it in. To
# build it by hand: copy the root frenfoil.desktop beside it, set pkgver, run `updpkgsums`.

pkgname=frenfoil-bin
_pkgname=frenfoil
pkgver=0.63.13
pkgrel=1
pkgdesc='e2e-only messenger on its own protocol, post-quantum'
arch=('x86_64')
url='https://git.josf.dev/josefandersson/frenfoil'
license=('AGPL-3.0-only')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss')
provides=("$_pkgname")
conflicts=("$_pkgname")
# Prebuilt electron and prebuilt native modules, so there is nothing to strip or split out.
options=('!strip' '!debug')

_relbase="${url}/releases/download/v${pkgver}"

# The .desktop file ships beside this PKGBUILD (and with it to the AUR), copied from the root one
# by ci-arch-prepare.sh so that stays the single source of truth. It used to be fetched from the
# tag's raw URL, which an anonymous client gets a login page from (#2667).
source=("${_pkgname}-${pkgver}-linux-x64.zip::${_relbase}/${_pkgname}-${pkgver}-linux-x64.zip"
        "${_pkgname}.desktop")
# Placeholders, not SKIP: an unverified download is worse than a build that refuses to start.
# CI substitutes the real hashes; building this dir by hand fails until `updpkgsums` is run.
sha256sums=('f52696f0afeb43c04296dd07471d24278c3102a759ae65cf8e060b1dd7e95b93' '8142a5f1117c646af8dd0fb4affc02e8cfca023f53fe1c4b91b5c68fa47b1013')

package() {
	install -dm755 "$pkgdir/opt/$_pkgname"
	cp -a "$srcdir/${_pkgname}-linux-x64/." "$pkgdir/opt/$_pkgname/"
	# cp -a applies the source directory's own mode to the destination, undoing the install
	# above. Releases up to 0.3.7 shipped that as 0700, which denied every non-root user.
	chmod 755 "$pkgdir/opt/$_pkgname"

	install -dm755 "$pkgdir/usr/bin"
	ln -s "/opt/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

	install -Dm644 "${_pkgname}.desktop" \
		"$pkgdir/usr/share/applications/$_pkgname.desktop"
	install -Dm644 "$pkgdir/opt/$_pkgname/resources/app/LICENSE" \
		"$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	# The bundle carries its own hicolor set, so the icons need no extra source.
	for icon in "$pkgdir/opt/$_pkgname/resources/icons/$_pkgname-"*.png; do
		size="${icon##*-}"
		install -Dm644 "$icon" \
			"$pkgdir/usr/share/icons/hicolor/${size%.png}x${size%.png}/apps/$_pkgname.png"
	done
}
