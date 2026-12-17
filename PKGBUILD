# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=aissasell
_gitname=lsi
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="Interactive ls built with rust"

pkgver=1.9.2
pkgrel=1
_gitversion=${pkgver}

arch=('x86_64' 'aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")

makedepends=('cargo')
depends=('glibc' 'libgcc')
optdepends=(
	'ffmpegthumbnailer: fast video thumbnail extraction in preview pane'
	'ffmpeg: fallback video thumbnail extraction and ffprobe metadata'
	'wl-clipboard: copy file paths to clipboard on Wayland'
	'xclip: copy file paths to clipboard on X11'
	'xsel: alternative clipboard backend for copying file paths on X11'
)

options=('!lto' '!strip')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/${_gitversion}.tar.gz")
sha256sums=('114678e7a39482796be252579f774ef7050dc527a47cbbdc80eaadf52818846d')


prepare() {
	cd "${pkgname}-${pkgver}" || exit

	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "${pkgname}-${pkgver}" || exit

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

check() {
	cd "${pkgname}-${pkgver}" || exit

	export CARGO_TARGET_DIR=target
	cargo test --frozen --release --all-features -- \
		--skip "ui::tests::renders_inline_viewport_standard_and_compact_heights" \
		--skip "ui::tests::renders_table_preview_and_help_modal_without_panicking"
}

package() {
	cd "${pkgname}-${pkgver}" || exit

	install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
