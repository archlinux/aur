# Maintainer: Patrick Northon <northon_patrick3@yahoo.ca>

pkgname=ctrlassist
pkgver=0.5.1
pkgrel=1
pkgdesc='Combine or split controllers into one or more virtual ones.'
arch=('x86_64' 'aarch64')
url='https://github.com/CtrlAssist/CtrlAssist'
license=('Apache-2.0')
depends=()
makedepends=('rust' 'cargo' 'fontconfig')
checkdepends=()
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('4bdf108b2fb0e23bd1c9ad83052047d2e4fd9bfb29a5852efefd24105cae5e9c8bccc0a7dbe74c77d4ddc376022b8431cc56e896581c0bca0ff1053b040f14a3')

_srcdir="CtrlAssist-$pkgver"

build() {
	cd "$_srcdir"
	RUSTUP_TOOLCHAIN=stable cargo build --release --target-dir="$srcdir/build"
}

package() {
	depends+=('systemd' 'libglvnd' 'wayland' 'libxkbcommon')

	install -Dm755 'build/release/ctrlassist'{,-gui,-hider} -t "${pkgdir}/usr/bin"

	cd "$_srcdir"
	install -Dm644 'packaging/freedesktop/io.github.ctrlassist.CtrlAssist.desktop' -t "${pkgdir}/usr/share/applications"
	install -Dm644 'packaging/freedesktop/io.github.ctrlassist.CtrlAssist.metainfo.xml' -t "${pkgdir}/usr/share/metainfo"
	install -Dm644 'packaging/modules-load/'* -t "${pkgdir}/usr/lib/modules-load.d"
	install -Dm644 'packaging/systemd/io.github.ctrlassist.CtrlAssist.'* -t "${pkgdir}/usr/share/dbus-1/services"
	install -Dm644 'packaging/systemd/ctrlassist-hider'{.socket,.service} -t "${pkgdir}/usr/lib/systemd/system"
	install -Dm644 'packaging/systemd/ctrlassist-'{daemon,tray}'.service' -t "${pkgdir}/usr/lib/systemd/user"
	install -Dm644 'packaging/systemd/user@.service.d-ctrlassist.conf' "${pkgdir}/usr/lib/systemd/system/user@.service.d/ctrlassist.conf"
	install -Dm644 'packaging/udev/'* -t "${pkgdir}/usr/lib/udev/rules.d"
	install -Dm644 'packaging/licensing/'* -t "${pkgdir}/usr/share/doc/ctrlassist"
	install -Dm644 'packaging/sysusers/'* -t "${pkgdir}/usr/lib/sysusers.d"
	#install -Dm644 'packaging/completions/ctrlassist.bash' "${pkgdir}/usr/share/bash-completion/completions/ctrlassist"
	#install -Dm644 'packaging/completions/ctrlassist.zsh' "${pkgdir}/usr/share/zsh/site-functions/_ctrlassist"
	#install -Dm644 'packaging/completions/ctrlassist.fish' "${pkgdir}/usr/share/fish/vendor_completions.d/ctrlassist.fish"
}
