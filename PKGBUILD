# Maintainer: Snowy Fluffy <snowy.lnnk@gmail.com>

: ${_branch:=main}
: ${_commit=}

_pkgname=openmouse-desktop
pkgname="$_pkgname-git"
pkgver=1.10.0.r272.g23bd974
pkgrel=1
pkgdesc='Native desktop app for configuring gaming mice and keyboards (GPUI/Rust, git version)'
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
makedepends=(
	'cargo'
	'git'
	'nodejs'
	'npm'
	'pkgconf'
)
optdepends=(
	'vulkan-driver: Vulkan GPU driver, required to draw the window (vulkan-radeon, vulkan-intel, nvidia-utils, ...)'
	'curl: update checks'
	'polkit: "Fix permissions" button for hidraw access (not needed with the bundled udev rule)'
)
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname" "$_pkgname-bin")
# makepkg's -flto=auto in CFLAGS leaves LTO bytecode in the C objects built by cargo (hidapi, quickjs),
# which the Rust linker cannot read: every hid_* symbol ends up undefined.
options=('!lto' '!debug')

_pkgsrc=OpenMouse-Desktop
source=("$_pkgsrc"::"git+$url.git${_commit:+#commit=$_commit}${_commit:-${_branch:+#branch=$_branch}}")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgsrc"
	printf '%s.r%s.g%s' \
		"$(sed -n 's/^version = "\(.*\)"/\1/p' gpui/Cargo.toml | head -1)" \
		"$(git rev-list --count HEAD)" \
		"$(git rev-parse --short=7 HEAD)"
}

prepare() {
	cd "$_pkgsrc"
	export CARGO_HOME="$srcdir/cargo-home"
	export RUSTUP_TOOLCHAIN=stable

	# build.rs bundles the protocol drivers with esbuild from the repo-root node_modules.
	npm ci --no-audit --no-fund --cache "$srcdir/npm-cache"

	# Fetch the crates now so build() can run offline.
	cd gpui
	cargo fetch --locked --target "$CARCH-unknown-linux-gnu"

	# The hidraw udev rule and its helper only exist inside the upstream installer
	# (byte-identical to the ones the app installs itself). Cut them out of the script;
	# the build fails loudly if upstream changes the layout.
	local marker out
	for marker in UDEV_RULE UDEV_HELPER; do
		out="$srcdir/openmouse-$marker"
		awk -v m="OPENMOUSE_$marker" '
			$0 ~ "<<.?" m ".?$" { on = 1; next }
			$0 == m { on = 0 }
			on' ../install-linux.sh > "$out"
		[[ -s $out ]] || { echo "could not extract $marker from install-linux.sh" >&2; return 1; }
	done
}

build() {
	cd "$_pkgsrc/gpui"
	export CARGO_HOME="$srcdir/cargo-home"
	export RUSTUP_TOOLCHAIN=stable
	cargo build --frozen --release --target-dir target
}

package() {
	cd "$_pkgsrc"

	install -Dm755 gpui/target/release/openmouse-gpui "$pkgdir/usr/bin/$_pkgname"
	install -Dm644 gpui/assets/logo.png "$pkgdir/usr/share/pixmaps/$_pkgname.png"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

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
