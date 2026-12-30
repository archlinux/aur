# Maintainer: Snowy Fluffy <snowy.lnnk@gmail.com>

: ${_branch:=main}
: ${_commit=}

_pkgname=tinydroid
pkgname="$_pkgname-git"
pkgver=0.11.5.r74.g3cd0615
pkgrel=1
pkgdesc='Run Android 11 apps in one process, without a virtual machine (git version)'
arch=('x86_64')
url='https://github.com/zhinea/tinydroid'
# The program is PolyForm Noncommercial, the bundled parts of Android 11 have their own licenses (see NOTICE).
license=('PolyForm-Noncommercial-1.0.0' 'Apache-2.0' 'GPL-2.0-only WITH Classpath-exception-2.0')
depends=(
	'bash'
	'glibc'
	'hicolor-icon-theme'
	'libgcc'
)
makedepends=(
	'cargo'
	'git'
	'jdk17-openjdk'
	'python'
	'zip'
)
optdepends=(
	'alsa-lib: sound'
	'android-tools: install and debug apps with adb (--adb)'
	'chromium: web pages inside apps (WebView)'
	'kdialog: file dialogs on KDE Plasma'
	'libglvnd: draw OpenGL ES with the graphics card'
	'noto-fonts-cjk: Chinese, Japanese and Korean text'
	'noto-fonts-emoji: emoji'
	'xorg-xwayland: the window on a Wayland desktop'
	'zenity: file dialogs'
)
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname" "$_pkgname-bin")
# image/ holds ARM64 libraries of Android, which must stay as they are.
options=('!strip' '!debug' '!lto')

_pkgsrc=tinydroid
# The part of Android 11 that runs unchanged. Upstream cuts it out of a system image of the
# Android SDK; it is taken from the last release instead. What belongs to one version of
# Tinydroid (its own Java code, the home screen, translations) is replaced below.
_imagever=0.11.5
# d8 and aapt2 as Google publishes them for Gradle, so the Android SDK is not needed.
_r8ver=8.13.25
_aapt2ver=8.13.2-14304508
_maven=https://dl.google.com/dl/android/maven2/com/android/tools
source=(
	"$_pkgsrc"::"git+$url.git${_commit:+#commit=$_commit}${_commit:-${_branch:+#branch=$_branch}}"
	"$url/releases/download/v$_imagever/$_pkgname-v$_imagever-linux-x86_64.tar.xz"
	"$_maven/r8/$_r8ver/r8-$_r8ver.jar"
	"$_maven/build/aapt2/$_aapt2ver/aapt2-$_aapt2ver-linux.jar"
)
noextract=("r8-$_r8ver.jar" "aapt2-$_aapt2ver-linux.jar")
sha256sums=('SKIP'
            'ea4dda0ab312f455ba64d6c276074c3736fa8a7643086c8d2b88c5ec30207730'
            '0d4f2f68c4fcbc9434eff122f41feb6fb1d98efd2faa530cec1abacab1cea03d'
            '839609d6d776d6dd60a02aa577d97193ce3e650cf1deaabf062321e23bbd6bf6')

pkgver() {
	cd "$_pkgsrc"
	git describe --long --tags --abbrev=7 --match 'v[0-9]*' \
		| sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	mkdir -p aapt2
	bsdtar -xf "aapt2-$_aapt2ver-linux.jar" -C aapt2

	cd "$_pkgsrc"
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

# Java sources to DEX: _dex <out folder> <class path> <source folder>...
_dex() {
	local out="$1" cp="$2"; shift 2
	rm -rf "$out"
	mkdir -p "$out/classes"
	find "$@" -name '*.java' -print0 | xargs -0 \
		javac -nowarn -encoding UTF-8 -g:source,lines --release 8 -cp "$cp" -d "$out/classes"
	(cd "$out/classes" && zip -qr ../classes.jar .)
	java -cp "$srcdir/r8-$_r8ver.jar" com.android.tools.r8.D8 --release --min-api 30 \
		--lib "$JAVA_HOME" \
		--classpath "${cp%%:*}" --output "$out" "$out/classes.jar"
}

build() {
	local image="$srcdir/image" stubs="$srcdir/stubs.jar" out="$srcdir/java"

	# The Java that upstream builds with; d8 can't read the classes of much newer ones.
	export JAVA_HOME=/usr/lib/jvm/java-17-openjdk
	export PATH="$JAVA_HOME/bin:$PATH"
	unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS

	rm -rf "$image" "$out"
	cp -r --preserve=links,timestamps "$_pkgname-linux-x86_64/image" "$image"
	chmod -R u=rwX,go=rX "$image"
	# indexes of the replaced files, the program makes its own
	rm -f "$image"/system/framework/{classes,facts}-*.idx

	cd "$_pkgsrc"

	# The same steps as tools/dev/java.sh, with the framework of the image to compile against.
	# (The script leaves out all of javax because the SDK has it, but a JDK has no microedition.)
	sed "s|b'Ljavax/'|b'Ljavax/crypto/',b'Ljavax/net/',b'Ljavax/security/',b'Ljavax/sql/',b'Ljavax/xml/'|" \
		tools/dev/dexstub.py > "$srcdir/dexstub.py"
	python -B "$srcdir/dexstub.py" "$stubs" "$image"/system/framework/classes*.dex
	_dex "$out/services" "$stubs" java
	mkdir -p "$out/res"
	"$srcdir/aapt2/aapt2" compile --dir apps/home/res -o "$out/res.zip"
	"$srcdir/aapt2/aapt2" link -o "$out/home.apk" -I "$image/system/framework/framework-res.apk" \
		--manifest apps/home/AndroidManifest.xml --java "$out/gen" --auto-add-overlay "$out/res.zip"
	_dex "$out/home" "$stubs:$out/services/classes.jar" apps/home/src "$out/gen"
	(cd "$out/home" && zip -q "$out/home.apk" classes.dex)

	install -m644 "$out/services/classes.dex" "$image/system/framework/tinydroid.dex"
	install -m644 "$out/home.apk" "$image/system/app/home.apk"
	install -m644 java/icu/translit66l.dat "$image/apex/com.android.i18n/etc/icu/"
	python -B tools/words.py "$image"
	python -B tools/arrange.py "$image"

	# RUSTFLAGS replaces the flags of .cargo/config.toml. Without "trace" there are no test switches.
	export RUSTFLAGS="$RUSTFLAGS -C target-cpu=x86-64-v2 --remap-path-prefix=$srcdir=/build --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}/registry/src=/cargo"
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release -p tinydroid --no-default-features
}

package() {
	install -Dm755 "$_pkgsrc/target/release/$_pkgname" "$pkgdir/opt/$_pkgname/$_pkgname"
	cp -r --preserve=links,timestamps image "$pkgdir/opt/$_pkgname/image"

	# Apps and their data go to the home directory instead of next to the program.
	# A --data given by the user comes later and wins.
	install -Dm755 /dev/stdin "$pkgdir/usr/bin/$_pkgname" <<-EOS
		#!/bin/bash
		exec /opt/$_pkgname/$_pkgname --data "\${XDG_DATA_HOME:-\$HOME/.local/share}/$_pkgname" "\$@"
	EOS

	install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_pkgname.desktop" <<-EOS
		[Desktop Entry]
		Type=Application
		Name=Tinydroid
		Comment=Run Android apps
		Exec=$_pkgname %f
		Icon=$_pkgname
		Terminal=false
		Categories=System;Emulator;
		MimeType=application/vnd.android.package-archive;
	EOS

	cd "$_pkgsrc"
	install -Dm644 assets/mascot.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
	install -Dm644 README.md docs/usage.md docs/privacy.md -t "$pkgdir/usr/share/doc/$_pkgname/"
	install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
	ln -s "/opt/$_pkgname/image/NOTICE.txt" "$pkgdir/usr/share/licenses/$pkgname/NOTICE.android"
}
