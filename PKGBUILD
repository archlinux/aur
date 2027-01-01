# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=marka-git
_pkgname=marka
pkgver=r445.c489c75
pkgrel=1
pkgdesc="Hyprland desktop shell built on GPUI"
arch=('x86_64')
url="https://github.com/ARKye03/marka"
license=('MIT')
depends=(
	'glibc' 'gcc-libs' 'systemd-libs' 'dbus' 'pam' 'util-linux'
	'wayland' 'libxkbcommon' 'libxcb' 'vulkan-icd-loader' 'fontconfig' 'freetype2'
	'alsa-lib' 'libpulse'
	'hyprland'
)
# rustup: rust-toolchain.toml pins the compiler version
# clang: bindgen (pam-sys) needs libclang
makedepends=('git' 'rustup' 'clang')
# marka-lock text tests need a system font
checkdepends=('ttf-dejavu')
optdepends=(
	'libjxl: JPEG XL wallpapers (cjxl)'
	'xdg-utils: open files and links'
	'wl-screenrec: screen recording'
)
provides=('marka')
conflicts=('marka')
backup=('etc/pam.d/marka-lock')
install=marka-git.install
# rust-lld can't read GCC LTO objects from wayland-backend's C shim
options=('!lto' '!debug')
source=("git+$url")
sha256sums=('SKIP')

_crates=(marka marka-clip marka-wall marka-net marka-bluez marka-lock marka-idle marka-caffeined)
_bins=(marka marka-clip marka-wall marka-net marka-bt marka-lock marka-idle marka-caffeine)
_daemons=(marka marka-clip marka-wall marka-idle marka-caffeine)

pkgver() {
	cd "$_pkgname" || exit
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	cd "$_pkgname" || exit
	rustup toolchain install
	cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
	cd "$_pkgname" || exit
	cargo build --frozen --release "${_crates[@]/#/-p}"
}

check() {
	cd "$_pkgname" || exit
	# debug profile: gpui debug_selector, used by view tests, needs debug_assertions
	cargo test --frozen --workspace
}

package() {
	cd "$_pkgname" || exit
	for b in "${_bins[@]}"; do
		install -Dm755 "target/release/$b" "$pkgdir/usr/bin/$b"
	done
	for d in "${_daemons[@]}"; do
		sed 's|%h/.local/bin|/usr/bin|' "contrib/systemd/$d.service" |
			install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/$d.service"
	done
	install -Dm644 contrib/marka-settings.desktop "$pkgdir/usr/share/applications/marka-settings.desktop"
	install -Dm644 contrib/pam/marka-lock "$pkgdir/etc/pam.d/marka-lock"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
