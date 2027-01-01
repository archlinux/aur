# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=bloodvault-git
_pkgname=BloodVault
pkgver=0.7.8.r1.ge23a6f7
pkgrel=1
pkgdesc="Native app for folders of Markdown notes, opens Obsidian vaults"
arch=('x86_64')
url="https://github.com/DevModee/BloodVault"
license=('MIT')
depends=(
	'curl'
	'fontconfig'
	'freetype2'
	'glibc'
	'harfbuzz'
	'hicolor-icon-theme'
	'libxcb'
	'libxkbcommon'
	'wayland'
	'wgpu-native>=29' # AUR
)
makedepends=('blood-lang' 'clang' 'git')
optdepends=(
	'wl-clipboard: paste images on Wayland'
	'xclip: paste images on X11'
)
provides=('bloodvault')
conflicts=('bloodvault')
options=('!lto' '!debug')
source=(
	"git+$url.git"
	"bloodvault.desktop"
)
sha256sums=('SKIP'
            '64501026c78236a5c7817417ceabcc482648bfccb7a7954bb1c3b54577df0360')

# Any installed blood works: it downloads the version pinned in package.blood
_blood() {
	env HOME="$srcdir/home" \
		XDG_CACHE_HOME="$srcdir/home/.cache" \
		XDG_CONFIG_HOME="$srcdir/home/.config" \
		XDG_STATE_HOME="$srcdir/home/.local/state" \
		BLOOD_TOOLCHAIN_AUTO=1 \
		BLOOD_CPU=generic \
		blood "$@"
}

pkgver() {
	cd "$_pkgname"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	if ! command -v blood >/dev/null; then
		echo "blood not found in PATH, install it from https://blood-lang.org or AUR (blood-lang)" >&2
		return 1
	fi
	mkdir -p home

	cd "$_pkgname"
	_blood pkg fetch
}

build() {
	cd "$_pkgname"
	_blood build -o dist/bloodvault
}

check() {
	cd "$_pkgname"
	_blood test src
}

package() {
	install -Dm644 bloodvault.desktop "$pkgdir/usr/share/applications/bloodvault.desktop"

	cd "$_pkgname"
	install -Dm755 dist/bloodvault "$pkgdir/usr/bin/bloodvault"
	install -Dm644 docs/logo-light.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/bloodvault.svg"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 vendor/quickjs/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.quickjs"
}
