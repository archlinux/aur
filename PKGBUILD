# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=texturecraft-bin
_pkgname=texturecraft
pkgver=0.6.1
pkgrel=2
pkgdesc="Paint PBR textures directly on 3D meshes (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/$_pkgname"
license=(
            'Apache-2.0' 'MIT' 'BSD-3-Clause' 'ISC' 'Unicode-3.0'
            'Ubuntu-font-1.0' 'Bitstream-Vera' 'OFL-1.1' 'Zlib' 'IJG'
)
depends=('dbus' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd'
         'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland')
depends_aarch64=('libxcb')
optdepends=(
            'flatpak: install Craft apps'
            'vulkan-driver: Vulkan rendering (falls back to OpenGL/EGL without one)'
            'xdg-desktop-portal: native open and save dialogs'
            'zenity: open and save dialogs when no portal is available'
            'xdg-utils: open links with xdg-open'
            'vulkan-icd-loader: GPU-accelerated rendering'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("epaint_default_fonts-0.37.0.tar.gz::https://static.crates.io/crates/epaint_default_fonts/epaint_default_fonts-0.37.0.crate")
sha256sums=('cfc1cc505827f4c23eedc297975a0fd038268d41293f389dd8ff3b574aefab19')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('e17d14a1ebb9f611da461708c29888750f982fdd7f0cd11e1690ec4a84068600')
sha256sums_aarch64=('57e69b79f02ddb196f28708a94b38c0777fdbe6afcf35d88735e4ec831c31288')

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