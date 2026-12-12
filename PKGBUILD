# Maintainer: Elia Nitsche <nitscheelia at gmail dot com>
pkgname="quantframe-git"
_pkgname=${pkgname%-git}
pkgver=1.6.31.r6.ga37a988
pkgrel=1
pkgdesc="algorithmic trading program for Warframe Market"
arch=("x86_64")
url="https://github.com/Kenya-DK/quantframe-react"
license=("GPL-3.0-only")
depends=(
	'webkit2gtk-4.1'		# tauri runtime
	'appmenu-gtk-module'	# global menu support
	'libappindicator-gtk3'	# tray support
)
makedepends=('git' 'nodejs' 'pnpm' 'rust' 'cargo' 'jq')
options=(!lto)	# fix linking error (coming from ring)
provides=(${_pkgname})
conflicts=(${_pkgname})
source=("${pkgname}::git+${url}")
sha512sums=("SKIP")

pkgver() {
	cd "${pkgname}"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}
prepare() {
	cd "${pkgname}"

	# remove pubkey
	jq '.plugins.updater.pubkey = ""' src-tauri/tauri.conf.json > tmp.json
	mv tmp.json src-tauri/tauri.conf.json

	# deactivate other build targets
	jq '.bundle.active = false' src-tauri/tauri.conf.json > tmp.json
	mv tmp.json src-tauri/tauri.conf.json

	# fetch dependencies
	pnpm install --frozen-lockfile
	cargo fetch --locked --target "$CARCH-unknown-linux-gnu" --manifest-path src-tauri/Cargo.toml
}
build() {
	cd "${pkgname}"

	pnpm tauri build -- --locked
}
package() {
	cd "${pkgname}"
	outputDir="./src-tauri/target/release"
	iconsDir="src-tauri/icons"

	install -Dm755 "${outputDir}/Quantframe" "${pkgdir}/usr/bin/${_pkgname}"

	# copy resources
	mkdir -p "${pkgdir}/usr/lib//Quantframe/resources"
	cp -r "${outputDir}/resources" "${pkgdir}/usr/lib/Quantframe/"

	# icons
	install -Dm644 "${iconsDir}/32x32.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/${_pkgname}.png"
	install -Dm644 "${iconsDir}/128x128.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/${_pkgname}.png"
	install -Dm644 "${iconsDir}/128x128@2x.png" "$pkgdir/usr/share/icons/hicolor/256x256@2x/apps/${_pkgname}.png"

	# desktop file
	install -dm755 "${pkgdir}/usr/share/applications"
	cat > "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<EOF
[Desktop Entry]
Name=Quantframe
Comment=${pkgdesc}
Exec=${_pkgname}
Icon=${_pkgname}
Terminal=false
Type=Application
Categories=Game;Utility;
EOF

	# license
	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
