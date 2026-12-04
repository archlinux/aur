# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=pomme-rs-git
pkgver=0.2.13.r0.g0000000
pkgrel=1
pkgdesc="PommeMC, a Minecraft client written in Rust and Vulkan from scratch (git version)"
arch=('x86_64')
url="https://github.com/PommeMC/Client"
license=('GPL-3.0-or-later')
depends=('dbus' 'gcc-libs' 'glibc' 'systemd-libs' 'vulkan-icd-loader' 'openal' 'alsa-lib' 'libpulse')
makedepends=('git' 'rustup' 'cmake' 'python' 'ninja' 'clang' 'shaderc' 'vulkan-headers' 'pkgconf')
provides=('pomme-client')
conflicts=('pomme-client' 'pomme-bin')
options=('!lto')
source=("$pkgname::git+$url.git"
        "SteelMC::git+https://github.com/Steel-Foundation/SteelMC.git")
sha256sums=('SKIP'
            'SKIP')

pkgver() {
	cd "$pkgname"
	git describe --long --tags --match 'client-v*' \
		| sed -E 's/^client-v([0-9.]+)\+[^-]+-([0-9]+)-g(.*)$/\1.r\2.g\3/'
}

prepare() {
	cd "$pkgname"

	# Use the local SteelMC clone instead of fetching the submodule again.
	git submodule init
	git config submodule.third_party/SteelMC.url "$srcdir/SteelMC"
	git -c protocol.file.allow=always submodule update

	# rust-toolchain.toml pins a nightly; make sure rustup has it.
	rustup show active-toolchain >/dev/null 2>&1 || rustup toolchain install
	cargo fetch --locked
}

build() {
	cd "$pkgname"
	export CARGO_TARGET_DIR=target
	export CARGO_PROFILE_RELEASE_LTO=off
	# Not setting POMME_RELEASE keeps the built-in self-updater disabled;
	# updates come from the package manager.
	cargo build -p pomme-client --release --frozen
}

package() {
	cd "$pkgname"

	install -Dm755 target/release/pomme-client "$pkgdir/usr/bin/pomme-client"

	install -Dm644 packaging/linux/pomme.desktop "$pkgdir/usr/share/applications/pomme.desktop"
	install -Dm644 pomme-client/assets/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/pomme.png"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 THIRD_PARTY_LICENSES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
}
