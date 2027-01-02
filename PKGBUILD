# Maintainer: Snowy Fluffy <snowy.lnnk@gmail.com>
pkgname=tinydroid-bin
_pkgname=tinydroid
pkgver=0.12.1
pkgrel=1
pkgdesc='Run Android 11 apps in one process, without a virtual machine (prebuilt)'
arch=('x86_64')
url='https://github.com/zhinea/tinydroid'
# The program is PolyForm Noncommercial, the bundled parts of Android 11 have their own licenses (see NOTICE).
license=('PolyForm-Noncommercial-1.0.0' 'Apache-2.0' 'GPL-2.0-only WITH Classpath-exception-2.0')
depends=(
	'bash'
	'glibc'
	'libgcc'
)
optdepends=(
	'android-tools: install and debug apps with adb (--adb)'
	'chromium: web pages inside apps (WebView)'
	'libglvnd: draw OpenGL ES with the graphics card'
	'noto-fonts-cjk: Chinese, Japanese and Korean text'
	'noto-fonts-emoji: emoji'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# image/ holds ARM64 libraries of Android, which must stay as they are.
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_pkgname-v$pkgver-linux-x86_64.tar.xz")
sha256sums=('b67337345b29e97c12462688a8828b718465191f5a01aac051018cf55ecfea29')

build() {
	cd "$_pkgname-linux-x86_64"

	# On its first start the program marks image/ with its version and refuses to run if it
	# can't. Under /opt users may not write there, so let it do that now.
	local stamp=image/system/etc/tinydroid.version
	rm -f "$stamp"
	timeout 60 "./$_pkgname" --data "$srcdir/storage" --no-stats --script 'wait 0' || true
	if [[ ! -s $stamp ]]; then
		echo "$stamp was not written, see above. If another Tinydroid is running, close it: there can be only one." >&2
		return 1
	fi
}

package() {
	cd "$_pkgname-linux-x86_64"

	install -dm755 "$pkgdir/opt/$_pkgname"
	install -m755 "$_pkgname" "$pkgdir/opt/$_pkgname/$_pkgname"
	cp -r --preserve=links,timestamps image "$pkgdir/opt/$_pkgname/image"
	# some files are readable by their owner only
	chmod -R u=rwX,go=rX "$pkgdir/opt/$_pkgname/image"

	# Apps and their data go to the home directory instead of next to the program.
	# A --data given by the user comes later and wins.
	install -Dm755 /dev/stdin "$pkgdir/usr/bin/$_pkgname" <<-EOS
		#!/bin/bash
		exec /opt/$_pkgname/$_pkgname --data "\${XDG_DATA_HOME:-\$HOME/.local/share}/$_pkgname" "\$@"
	EOS

	install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname/"
	install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
	ln -s "/opt/$_pkgname/image/NOTICE.txt" "$pkgdir/usr/share/licenses/$pkgname/NOTICE.android"
}
