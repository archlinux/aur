# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=pdfcraft-bin
_pkgname=pdfcraft
pkgver=0.23.2
pkgrel=2
pkgdesc="Open-source native PDF workbench, Acrobat alternative (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/pdfcraft"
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
            'xdg-utils: open links with xdg-open' 'cups: printing'
            'tesseract: OCR of scanned pages'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('82285d45bd9ca450ac4531328d45bb25f1a6063ce9a8ef3e80ca76578ea4857e')
sha256sums_aarch64=('77a7de0e073891b60b47f114aca292762fcd98e78b4cdb4eb06fa742284ef5f3')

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
	cp -a "$_root/share/doc/$_pkgname/licenses/." "$_l/"
}
