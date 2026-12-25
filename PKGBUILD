# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=figcraft-bin
_pkgname=figcraft
pkgver=0.19.0
pkgrel=2
pkgdesc="Open-source interface design and prototyping app, Figma alternative (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/figcraft"
license=(
            'Apache-2.0' 'MIT' 'BSD-3-Clause' 'ISC' 'Unicode-3.0'
            'Ubuntu-font-1.0' 'Bitstream-Vera' 'OFL-1.1' 'Zlib' 'IJG'
)
depends=('dbus' 'fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd'
         'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland')
optdepends=(
            'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
            'xdg-desktop-portal: native open and save dialogs'
            'zenity: open and save dialogs when no portal is available'
            'xdg-utils: open links with xdg-open'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("epaint_default_fonts-0.37.0.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-0.37.0.crate")
sha256sums=('cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('fd640e7b3af81a5a8661c808f353ce4f0902d2e05af111f61af9e8d603433b60')
sha256sums_aarch64=('72bc333c62bfd53997e82a4e6ce01bbc309549b24c3da2345f48e6960eaac2e8')

package() {
	local _root="$srcdir/$_pkgname-$pkgver-linux-$CARCH"
	install -Dm755 "$_root/bin/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
	install -Dm755 "$_root/bin/$_pkgname-cli" "$pkgdir/usr/bin/$_pkgname-cli"
	cp -a "$_root/share" "$pkgdir/usr/share"
	install -Dm644 "$_root/share/doc/$_pkgname/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
	install -Dm644 "$_root/share/doc/$_pkgname/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
	local _l="$pkgdir/usr/share/licenses/$pkgname"
	install -Dm644 "$_root/share/doc/$_pkgname/NOTICE" "$_l/NOTICE"
	for _f in "$_root/share/doc/$_pkgname"/OFL-*.txt; do
		[[ -e "$_f" ]] || continue
		install -Dm644 "$_f" "$_l/$(basename "$_f")"
	done
	local _f="$srcdir/epaint_default_fonts-0.37.0/fonts"
	install -Dm644 "$_f/OFL.txt" "$_l/egui-NotoEmoji-OFL.txt"
	install -Dm644 "$_f/UFL.txt" "$_l/egui-Ubuntu-UFL.txt"
	install -Dm644 "$_f/Hack-Regular.txt" "$_l/egui-Hack.txt"
	install -Dm644 "$_f/emoji-icon-font-mit-license.txt" "$_l/egui-emoji-icon-font-MIT.txt"
}