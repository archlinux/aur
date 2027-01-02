# Maintainer: TheKing <archlinux.mourner080@passmail.net>
pkgname=norisk-client-launcher-git
pkgver=r3700.62c4264e
pkgrel=1
pkgdesc='Launcher for the NoRisk Client, a Minecraft client'
arch=('x86_64')
url='https://norisk.gg/'
license=('GPL-3.0-only')
# libayatana-appindicator is loaded at runtime for the tray icon, ldd does not show it
depends=('alsa-lib' 'cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libayatana-appindicator'
         'libgcc' 'libseccomp' 'libsoup3' 'openssl' 'webkit2gtk-4.1' 'xz')
makedepends=('git' 'rust' 'nodejs' 'clang' 'lld' 'yarn' 'jdk17-openjdk' 'gst-plugins-base-libs' 'libpulse')
provides=('norisk-client-launcher')
conflicts=('norisk-client-launcher' 'norisk-client-launcher-nvidia' 'noriskclient-launcher' 'noriskclient-launcher-git' 'no-risk-client' 'no-risk-client-bin')
source=('nrclauncher::git+https://github.com/NoRiskClient/noriskclient-launcher.git'
        'norisk-launcher.desktop')
sha256sums=('SKIP'
            '49b552bb46e08ae2d9d70ff4ea459bdeba28e4d97883126f89b6039e991c5e6e')

pkgver() {
	cd "$srcdir/nrclauncher"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "$srcdir/nrclauncher"
	# modrinth-sandbox builds a Java agent with a Gradle toolchain pinned to 17
	export JAVA_HOME=/usr/lib/jvm/java-17-openjdk
	yarn install --frozen-lockfile
	env RUSTFLAGS='-Clinker=clang -Clink-arg=-fuse-ld=lld' CC=clang yarn run tauri build -- --no-bundle
}

package() {
	cd "$srcdir/nrclauncher"
	install -Dm755 src-tauri/target/release/noriskclient-launcher-v3 "$pkgdir/usr/bin/noriskclient-launcher-v3"
	ln -s /usr/bin/noriskclient-launcher-v3 "$pkgdir/usr/bin/norisk-client"
	install -Dm644 "$srcdir/norisk-launcher.desktop" "$pkgdir/usr/share/applications/norisk-launcher.desktop"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 'src-tauri/icons/128x128@2x.png' "$pkgdir/usr/share/icons/hicolor/256x256/apps/noriskclient-launcher-v3.png"
}
