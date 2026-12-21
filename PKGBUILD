# Maintainer: metamacro <metamacro@tuta.com>
# SPDX-License-Identifier: 0BSD

pkgname=workdirs
pkgver=0.1.0
pkgrel=1
pkgdesc="Jump to the working directory of another interactive shell on Linux"
arch=('x86_64')
url="https://codeberg.org/metamacro/workdirs"
license=('GPL-2.0-only')
makedepends=('cargo')
optdepends=('bash: ws command with TAB completion'
            'zsh: ws command with TAB completion'
            'fish: ws command with TAB completion'
            'nushell: ws command with TAB completion'
            'fzf: fuzzy picker over the same list (FZF_ALT_C_COMMAND=workdirs)')
install="${pkgname}.install"

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
b2sums=('9c81b701a15cabb843bbd9e0e21aa6939aaaaba85d24f508d88c81bed51f1eb7b693e5ae15d9902c43351fa2c8187ed9fce668b54f0aa8fbb9076ee11fe820ec')

prepare() {
	cd "${pkgname}"

	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "${pkgname}"

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	# Upstream links glibc statically through .cargo/config.toml, to skip the dynamic loader
	# on every TAB. makepkg's RUSTFLAGS override that file, so repeat it here.
	RUSTFLAGS+=" -C target-feature=+crt-static"

	# No build user's home directory in the binary
	RUSTFLAGS+=" --remap-path-prefix=${CARGO_HOME:-${HOME}/.cargo}=/cargo"

	cargo build --frozen --release
}

package() {
	cd "${pkgname}"

	install -Dm755 target/release/workdirs -t "${pkgdir}/usr/bin/"
	install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
