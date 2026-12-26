# Maintainer: Alexis Rossfelder <alexis.aur@liteapp.fr>
pkgname=apps2samsung-bin
pkgver=3.3.1
pkgrel=3
pkgdesc="One-click app installer for Samsung TVs and projectors (Tizen)"
arch=('x86_64' 'aarch64')
url="https://apps2samsung.madebypatrick.nl"
license=('GPL-3.0-only')
depends=('fontconfig' 'libgcc' 'libstdc++' 'icu' 'libglvnd' 'libice' 'libsm' 'libx11' 'libxcursor'
         'libxext' 'libxfixes' 'libxi' 'libxrandr' 'openssl')
optdepends=('gtk3: native file dialogs'
            'krb5: GSSAPI authentication'
            'vulkan-icd-loader: Vulkan rendering support')
provides=('apps2samsung')
conflicts=('apps2samsung')
options=('!strip')

_raw="https://raw.githubusercontent.com/Apps2Samsung/Apps2Samsung/v$pkgver"
_rel="https://github.com/Apps2Samsung/Apps2Samsung/releases/download/v$pkgver"
source=("$pkgname-LICENSE-$pkgver::$_raw/LICENSE"
        "$pkgname-NOTICE-$pkgver.md::$_raw/NOTICE.md")
source_x86_64=("Apps2Samsung-v$pkgver-linux-x64.tar.gz::$_rel/Apps2Samsung-v$pkgver-linux-x64.tar.gz")
source_aarch64=("Apps2Samsung-v$pkgver-linux-arm64.tar.gz::$_rel/Apps2Samsung-v$pkgver-linux-arm64.tar.gz")

sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '41555e7cd51ebafaf4b53f9d603675c477e51c9f31d8905c67c6c39fe324ca3c')
sha256sums_x86_64=('9e3388a87c42626fba3a51053524d2d358c71e4469ae1d07c4b7b8b44f1eedbc')
sha256sums_aarch64=('55ad74fe26b6332f50a7a6b03267ebef9f0a717e612d18c7ca83fa006a272623')

package() {
	install -d "$pkgdir/usr/lib/$pkgname"
	cp -r "$srcdir/Apps2Samsung" "$srcdir/Assets" \
		"$srcdir/libHarfBuzzSharp.so" "$srcdir/libSkiaSharp.so" \
		"$pkgdir/usr/lib/$pkgname/"
	chmod 755 "$pkgdir/usr/lib/$pkgname/Apps2Samsung"
	echo "$pkgver" > "$pkgdir/usr/lib/$pkgname/.version"

	# Upstream writes logs and caches next to its own binary, so /usr/lib
	# (read-only) can't be executed from directly. The wrapper mirrors a
	# writable copy into the user's data dir and runs from there, refreshing
	# it whenever the installed package version changes.
	install -Dm755 /dev/stdin "$pkgdir/usr/bin/apps2samsung" <<-EOF
	#!/bin/sh
	set -e
	install_dir="/usr/lib/$pkgname"
	data_dir="\${XDG_DATA_HOME:-\$HOME/.local/share}/$pkgname"
	installed_version=\$(cat "\$data_dir/.version" 2>/dev/null || true)
	current_version=\$(cat "\$install_dir/.version")

	if [ "\$installed_version" != "\$current_version" ]; then
		mkdir -p "\$data_dir"
		cp -r "\$install_dir/." "\$data_dir/"
		chmod -R u+w "\$data_dir"
	fi

	cd "\$data_dir"
	exec ./Apps2Samsung "\$@"
	EOF

	install -Dm644 "$srcdir/Assets/jelly2sams.png" \
		"$pkgdir/usr/share/pixmaps/apps2samsung.png"

	# Upstream's notice file carries the attributions for the bundled third-party code.
	install -Dm644 "$srcdir/$pkgname-LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$srcdir/$pkgname-NOTICE-$pkgver.md" "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"

	install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/apps2samsung.desktop" <<-EOF
	[Desktop Entry]
	Version=1.0
	Type=Application
	Name=Apps2Samsung
	Comment=Install any app on Samsung TVs, projectors and smart monitors
	Icon=apps2samsung
	Terminal=false
	Categories=Utility;Network;
	StartupNotify=true
	MimeType=application/x-apps2samsung;
	Exec=apps2samsung
	EOF
}
