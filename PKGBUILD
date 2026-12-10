# Maintainer: Josef Andersson <josefandersson@tuta.io>
#
# Installs the prebuilt bundle from a published release, with no build step. The from-source
# package is the PKGBUILD at the repo root; this one exists so Arch users get updates
# through pacman without rebuilding electron.
#
# pkgver and both hashes are rewritten by packaging/ci-arch-prepare.sh, so all three stay
# placeholders here. This file is never built as committed, only after CI has filled it in. To
# build it by hand: copy the root frenly.desktop beside it, set pkgver, run `updpkgsums`.
#
# It takes the place of frenfoil-bin, the package from before the Frenly rename, which stays on the AUR
# as it was: an upgrade replaces it, and /usr/bin/frenfoil stays, a link for users' scripts and
# autostart entries.

pkgname=frenly-bin
_pkgname=frenly
_former=frenfoil
pkgver=0.63.22
pkgrel=1
pkgdesc='e2e-only messenger on its own protocol, post-quantum'
arch=('x86_64')
url='https://git.josf.dev/josefandersson/frenfoil'
license=('AGPL-3.0-only')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss')
provides=("$_pkgname" "$_former")
conflicts=("$_pkgname" "$_former" "$_former-bin")
replaces=("$_former-bin")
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
sha256sums=('4e0aff2b718e48eb7fd140dc710725f3c03a5c5a81bab1946dd6d03340fbe257' '2ef78774ddd2bea74ee773690a8510996d2f9217fa34252494fcc0f32449e388')

package() {
	install -dm755 "$pkgdir/opt/$_pkgname"
	cp -a "$srcdir/${_pkgname}-linux-x64/." "$pkgdir/opt/$_pkgname/"
	# cp -a applies the source directory's own mode to the destination, undoing the install
	# above. Releases up to 0.3.7 shipped that as 0700, which denied every non-root user.
	chmod 755 "$pkgdir/opt/$_pkgname"

	install -dm755 "$pkgdir/usr/bin"
	ln -s "/opt/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
	ln -s "/opt/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_former"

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
