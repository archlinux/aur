# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgname="usbguard-gui"
pkgver=0.2.1
pkgrel=1
pkgdesc="Desktop interface for USBGuard: see and control which USB devices may connect"

_git_author="onyks-os"
_git_name="USBGuardGUI"
_git_version="v${pkgver}"

_crate_package="${pkgname}"
_crate_version="${pkgver}"

_execname=usbguard-gui

license=('MIT')
arch=('x86_64' 'aarch64')

_url_crates="https://crates.io/crates/${_crate_package}"
_url_github="https://github.com/${_git_author}/${_git_name}"
url="${_url_github}"

provides=("${_execname}")

makedepends=('cargo' 'gettext')
depends=('usbguard' 'glibc' 'libgcc' 'gtk4' 'pango' 'dconf' 'libadwaita' 'glib2')
optdepends=('apparmor: required for managed Tor when the kernel selects AppArmor'
			'networkmanager: required VPN mode'
			'wireguard-tools: required VPN mode')

options=('!lto')

source=("${pkgname}-${pkgver}.tgz::${_url_github}/archive/${_git_version}.tar.gz")
sha256sums=('80225441e45924f39a7570566af3e590f605dd4746fc5581b401b85fb215fa18')

prepare() {
	cd "${_git_name}-${_git_version#v}" || exit

	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "${_git_name}-${_git_version#v}" || exit

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "${_git_name}-${_git_version#v}" || exit

	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --lib
}

package() {
	cd "${_git_name}-${_git_version#v}" || exit

	local id=io.github.onyks_os.UsbguardGui

	install -Dm755 target/release/usbguard-gui "${pkgdir}/usr/bin/usbguard-gui"

	for lang in $(grep -v '^#' po/LINGUAS); do
		install -d "${pkgdir}/usr/share/locale/${lang}/LC_MESSAGES"
		msgfmt -o "${pkgdir}/usr/share/locale/${lang}/LC_MESSAGES/usbguard-gui.mo" "po/${lang}.po"
	done

	install -Dm644 "data/${id}.desktop" "${pkgdir}/usr/share/applications/${id}.desktop"
	install -Dm644 "data/${id}.metainfo.xml" "${pkgdir}/usr/share/metainfo/${id}.metainfo.xml"
	install -Dm644 "data/${id}.gschema.xml" "${pkgdir}/usr/share/glib-2.0/schemas/${id}.gschema.xml"
	install -Dm644 "data/icons/hicolor/scalable/apps/${id}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${id}.svg"
	install -Dm644 "data/icons/hicolor/symbolic/apps/${id}-symbolic.svg" "${pkgdir}/usr/share/icons/hicolor/symbolic/apps/${id}-symbolic.svg"

	# Shipped inert: installing it is the administrator's decision.
	install -Dm644 "packaging/70-usbguard-gui.rules.example" "${pkgdir}/usr/share/doc/${pkgname}/examples/70-usbguard-gui.rules.example"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
