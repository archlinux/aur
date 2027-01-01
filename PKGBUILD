# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=maeve-git
_pkgname=maeve
pkgver=r39.147e8d0
pkgrel=1
pkgdesc="Compare Mercado Libre and TEMU listings by landed cost"
arch=('x86_64')
url="https://github.com/ARKye03/maeve"
license=('MIT')
depends=(
	'gcc-libs'
	'glibc'
	'vulkan-icd-loader'
	'wayland'
	'libxkbcommon'
	'libxkbcommon-x11'
	'libx11'
	'libxcursor'
	'libxi'
	'hicolor-icon-theme'
	'dbus'
	'uv'
	'xdg-utils'
)
makedepends=('cargo' 'git')
checkdepends=('python')
optdepends=('org.freedesktop.secrets: store the Gemini API key')
provides=('maeve')
conflicts=('maeve')
# rust-lld can't read GCC LTO objects from wayland-backend's C shim
options=('!lto' '!debug')
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	export RUSTUP_TOOLCHAIN=stable
	cd "$_pkgname"
	cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cd "$_pkgname"
	cargo build --frozen --release
}

check() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cd "$_pkgname"
	cargo test --frozen --release
}

package() {
	cd "$_pkgname"
	install -Dm755 target/release/maeve "$pkgdir/usr/bin/maeve"
	install -Dm644 -t "$pkgdir/usr/lib/maeve/scraper" scraper/{pyproject.toml,uv.lock,.python-version,README.md}
	(cd scraper && find maeve_scraper -name '*.py' -exec install -Dm644 {} "$pkgdir/usr/lib/maeve/scraper/{}" \;)
	install -d "$pkgdir/usr/share/maeve"
	cp -r --no-preserve=ownership extension "$pkgdir/usr/share/maeve/"
	install -Dm644 packaging/arch/maeve.desktop "$pkgdir/usr/share/applications/maeve.desktop"
	install -Dm644 assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/maeve.svg"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
