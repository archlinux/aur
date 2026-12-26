# Maintainer: jaoppb <joaopedroperes06@gmail.com>
pkgname=cranky
pkgver=0.23.0
pkgrel=1
pkgdesc="A minimalist, performant, and modular bar for Hyprland"
arch=('x86_64' 'aarch64')
url="https://github.com/jaoppb/cranky"
license=('MIT')
depends=('glibc' 'libgcc' 'libxkbcommon' 'fontconfig' 'dbus'
         'ttf-martian-mono-nerd')
optdepends=('uwsm: for systemd session management'
            'pulse-native-provider: volume state for the audio signal')
makedepends=('cargo' 'pkgconf')
# The text rendering unit tests need a font, which a clean chroot lacks.
checkdepends=('ttf-dejavu')
# makepkg's default lto compiles the vendored Lua to GCC LTO bytecode, which
# the Rust linker cannot read: the link fails on every lua_* symbol.
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('cf3b07f548a5bb0e47b07ce1a119f5271fa81c97a40703d7922bc38b27cebcec')

prepare() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	export CARGO_HOME="${srcdir}/cargo-home"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	export CARGO_HOME="${srcdir}/cargo-home"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	# A package build may use a newer Rust than the one flake.lock pins; the
	# lints Cargo.toml denies must not fail it.
	export RUSTFLAGS="${RUSTFLAGS:-} --cap-lints warn"
	# makepkg strips, and splits cranky-debug when makepkg.conf asks for it;
	# the release profile's own strip would leave that package empty.
	export CARGO_PROFILE_RELEASE_STRIP=none
	cargo build --frozen --release --all-features
}

check() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	export CARGO_HOME="${srcdir}/cargo-home"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export RUSTFLAGS="${RUSTFLAGS:-} --cap-lints warn"
	# Unit tests only: the integration tests need dbus-daemon, a headless sway
	# and grim, and crates/app/tests/architecture.rs is a gate for the repository.
	# Where ttf-martian-mono-nerd installs, for the tests that draw with it alone.
	export CRANKY_GOLDEN_FONT_DIR=/usr/share/fonts/TTF
	# Where ttf-dejavu installs, for the tests of font weights.
	export CRANKY_PROPORTIONAL_FONT_DIR=/usr/share/fonts/TTF
	cargo test --frozen --workspace --lib --bins
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

	install -Dm644 "contrib/systemd/${pkgname}.service" "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"
	install -Dm644 "contrib/systemd/${pkgname}-uwsm.service" "${pkgdir}/usr/lib/systemd/user/${pkgname}-uwsm.service"
}

