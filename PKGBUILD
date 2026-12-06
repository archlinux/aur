# Maintainer: Fabian Hartmann <worldwidefab+arch gmail com>
_pkgname='Ambermoon.net'
pkgname=ambermoon-net-bin
pkgver=1.17.0
pkgrel=1
pkgdesc="C# rewrite of the 1993 Amiga RPG Ambermoon (prebuilt binary)"
arch=('x86_64')
url="https://github.com/Pyrdacor/Ambermoon.net"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'libglvnd' 'openal' 'hicolor-icon-theme')
provides=("ambermoon-net=${pkgver}")
conflicts=('ambermoon-net')
# Self-contained single-file .NET bundle: stripping would corrupt it
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-Linux.tar.gz")
sha256sums=('90bfce775c1a00583bbbf350a7cc39a91e3a43ef0a186c2f37e52b112fa9dd9d')

package() {
	cd "${srcdir}"

	# Game binary (AmbermoonPatcher, the built-in self-updater, is left out:
	# updates are handled by pacman)
	install -Dm755 Ambermoon.net "${pkgdir}/opt/Ambermoon.net/Ambermoon.net"

	# Launcher
	install -d "${pkgdir}/usr/bin"
	cat > "${pkgdir}/usr/bin/ambermoon-net" <<'EOF'
#!/bin/sh
cd /opt/Ambermoon.net
exec ./Ambermoon.net "$@"
EOF
	chmod 755 "${pkgdir}/usr/bin/ambermoon-net"

	# Icons
	for size in 16 32 48 128 256 512; do
		install -Dm644 "icons/ambermoon-icon_${size}x${size}.png" \
			"${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/ambermoon-net.png"
	done

	# Desktop entry
	install -d "${pkgdir}/usr/share/applications"
	cat > "${pkgdir}/usr/share/applications/ambermoon-net.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Ambermoon.net
GenericName=Role-Playing Game
Comment=${pkgdesc%% (*}
Exec=ambermoon-net
Icon=ambermoon-net
Terminal=false
Categories=Game;RolePlaying;
EOF

	# Documentation and extras (manual, map, rune table, walkthrough)
	local docdir="${pkgdir}/usr/share/doc/${pkgname}"
	install -Dm644 -t "${docdir}" \
		readme.txt changelog.txt Walkthrough.txt Controls.pdf \
		AmbermoonManualEnglish.pdf AmbermoonMap.pdf AmbermoonMap.html \
		AmbermoonRuneTable.png
	install -Dm644 -t "${docdir}/AmbermoonMapLayers" AmbermoonMapLayers/*
}
