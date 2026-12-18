# Maintainer: hyperpuncher
pkgname=darkline-git
pkgver=r2165.98fa4d6
pkgrel=1
pkgdesc='Native PDF reader, editor, and CLI built in Rust'
arch=('x86_64' 'aarch64')
url='https://github.com/anomalyco/darkline'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'hicolor-icon-theme')
makedepends=('cargo' 'git' 'libxkbcommon')
optdepends=(
	'vulkan-icd-loader: GPU-accelerated PDF rendering'
	'vulkan-driver: Vulkan GPU driver for GPU-accelerated rendering'
	'wayland: Wayland display support'
	'libxkbcommon: keyboard input on Wayland and X11'
	'libxkbcommon-x11: keyboard input on X11'
	'fontconfig: system font discovery'
	'libx11: X11 display support'
	'libxcursor: X11 cursor themes'
	'xdg-desktop-portal: native file dialogs and printing'
)
provides=("darkline=${pkgver}")
conflicts=('darkline')
options=('!lto')
source=("darkline::git+${url}.git#branch=dev")
sha256sums=('SKIP')

pkgver() {
	cd "${srcdir}/darkline"
	local tag
	if tag=$(git describe --tags --long --match 'v[0-9]*' --abbrev=7 2>/dev/null); then
		printf '%s\n' "$tag" | sed 's/^v//;s/-/.r/;s/-/./g'
	else
		printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
	fi
}

prepare() {
	cd "${srcdir}/darkline"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "${srcdir}/darkline"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release -p reader-desktop -p reader-cli
}

package() {
	cd "${srcdir}/darkline"
	local id='anomaly.darkline'
	install -Dm755 target/release/reader-desktop "${pkgdir}/usr/bin/darkline-desktop"
	install -Dm755 target/release/darkline "${pkgdir}/usr/bin/darkline"
	local size
	for size in 16 24 32 36 48 64 128 256 512; do
		install -Dm644 "apps/desktop/assets/icon/png/icon-${size}.png" \
			"${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/${id}.png"
	done
	install -Dm644 apps/desktop/assets/icon/icon.svg \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/${id}.svg"
	{
		sed -e 's|@NAME@|Darkline|g' -e "s|@ID@|${id}|g" -e 's|@EXEC@|darkline-desktop|g' \
			-e "s|@GENERIC@|$(sed -n 's/^desktop-generic-name = //p' crates/i18n/locales/en.ftl)|" \
			-e "s|@COMMENT@|$(sed -n 's/^setup-tagline = //p' crates/i18n/locales/en.ftl)|" \
			packaging/linux/app.desktop
		local file tag loc generic comment
		for file in crates/i18n/locales/*.ftl; do
			tag=${file##*/}
			tag=${tag%.ftl}
			case "$tag" in
			en) continue ;;
			zh-Hans) loc=zh_CN ;;
			zh-Hant) loc=zh_TW ;;
			*) loc=${tag//-/_} ;;
			esac
			generic=$(sed -n 's/^desktop-generic-name = //p' "$file")
			comment=$(sed -n 's/^setup-tagline = //p' "$file")
			[[ -n $generic ]] && printf 'GenericName[%s]=%s\n' "$loc" "$generic"
			[[ -n $comment ]] && printf 'Comment[%s]=%s\n' "$loc" "$comment"
		done
	} | install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${id}.desktop"
}
