# Maintainer: Snowy Fluffy <snowy.lnnk@gmail.com>
pkgname=openmouse-desktop-bin
_pkgname=openmouse-desktop
pkgver=1.10.1
pkgrel=1
pkgdesc='Native desktop app for configuring gaming mice and keyboards (GPUI/Rust, prebuilt)'
arch=('x86_64')
url='https://github.com/OpenMouse-Project/Desktop'
license=('AGPL-3.0-or-later')
depends=(
	'gcc-libs'
	'glibc'
	'libxcb'
	'libxkbcommon'
	'libxkbcommon-x11'
	'systemd-libs'
	'vulkan-icd-loader'
	'wayland'
)
optdepends=(
	'vulkan-driver: Vulkan GPU driver, required to draw the window (vulkan-radeon, vulkan-intel, nvidia-utils, ...)'
	'curl: update checks'
	'polkit: "Fix permissions" button for hidraw access (not needed with the bundled udev rule)'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-linux-x86_64.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/OpenMouse-Project/Desktop/v$pkgver/LICENSE"
        "install-linux-$pkgver.sh::https://raw.githubusercontent.com/OpenMouse-Project/Desktop/v$pkgver/install-linux.sh")
noextract=("$_pkgname-$pkgver-x86_64.tar.gz")
sha256sums=('9af091601593ae3fa8a92ad7945a3473976828b48dc42fe892a1941893de1be0'
            '429cc8696668f427bbce064e7527bc1ed0f74ad0e99f44419af22836993d73b3'
            'bd80c54ac90595525ed83a4df76781874f14f7fb324391f9eac21c298e2a7481')

prepare() {
	# The hidraw udev rule and its helper only exist inside the upstream installer
	# (byte-identical to the ones the app installs itself). Cut them out of the script;
	# the build fails loudly if upstream changes the layout.
	local script="install-linux-$pkgver.sh" marker out
	for marker in UDEV_RULE UDEV_HELPER; do
		out="$srcdir/openmouse-$marker"
		awk -v m="OPENMOUSE_$marker" '
			$0 ~ "<<.?" m ".?$" { on = 1; next }
			$0 == m { on = 0 }
			on' "$script" > "$out"
		[[ -s $out ]] || { echo "could not extract $marker from $script" >&2; return 1; }
	done
}

package() {
	bsdtar -xf "$srcdir/$_pkgname-$pkgver-x86_64.tar.gz" --no-same-owner -C "$srcdir"
	cd "$srcdir/$_pkgname"

	install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
	install -Dm644 openmouse-app-icon.png "$pkgdir/usr/share/pixmaps/$_pkgname.png"
	install -Dm644 README-LINUX.txt "$pkgdir/usr/share/doc/$_pkgname/README-LINUX.txt"
	install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	cat > "$srcdir/$_pkgname.desktop" <<-EOF
		[Desktop Entry]
		Type=Application
		Name=OpenMouse Desktop
		Comment=Configure gaming mice and keyboards
		Exec=$_pkgname
		Icon=$_pkgname
		Terminal=false
		Categories=Utility;Settings;HardwareSettings;
	EOF
	install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"

	# Mouse-only hidraw access for the logged-in user (logind uaccess), same logic as the
	# upstream installer, but under /usr/lib/udev so it is owned by the package.
	sed -e 's|@ACCESS@|TAG+="uaccess"|' \
	    -e 's|/etc/udev/|/usr/lib/udev/|g' "$srcdir/openmouse-UDEV_RULE" |
		install -Dm644 /dev/stdin "$pkgdir/usr/lib/udev/rules.d/69-openmouse-desktop.rules"
	sed -e 's|/etc/udev/rules.d/|/usr/lib/udev/rules.d/|g' "$srcdir/openmouse-UDEV_HELPER" |
		install -Dm755 /dev/stdin "$pkgdir/usr/lib/udev/openmouse-desktop-is-mouse"
}
