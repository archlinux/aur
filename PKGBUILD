# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: mealet <workjason34@gmail.com>

_gitauthor=zeen-lang
_gitname=zeen
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="Compiler, language server and package manager of the Zeen language"

pkgver=0.6.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64-gnu' 'linux-aarch64-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

conflicts=("${pkgname%-bin}")

makedepends=('cargo' 'llvm')
depends=('glibc' 'libgcc' 'llvm-libs')

options=('!lto' '!strip')

source=("${pkgname}-${pkgver}.tgz::${_ghurl}/archive/${_gitversion}.tar.gz" "zora::git+https://github.com/zeen-lang/zora")
sha256sums=('9985845ac68734dc8cefe9af7f4d0f2d7fdb0efb2ce84ce6126f3dd6d49637b2'
            'SKIP')


prepare() {
	cd "${pkgname}-${pkgver}" || exit

	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --manifest-path compiler/Cargo.toml
	cargo fetch --locked --manifest-path lsp/Cargo.toml
	cargo fetch --locked --manifest-path "$srcdir/zora/Cargo.toml"
}

build() {
    cd "${pkgname}-${pkgver}" || exit

	export RUSTUP_TOOLCHAIN=stable
	cargo build --frozen --release --manifest-path compiler/Cargo.toml -p zeen --features llvm-dynamic
	cargo build --frozen --release --manifest-path lsp/Cargo.toml
	cargo build --frozen --release --manifest-path "$srcdir/zora/Cargo.toml"
}

check() {
    cd "${pkgname}-${pkgver}" || exit

	export RUSTUP_TOOLCHAIN=stable
	export ZEEN_STD="$PWD/lib/std"
	cargo test --frozen --manifest-path compiler/Cargo.toml --workspace -- --skip "golden_system_tests"
	cargo test --frozen --manifest-path lsp/Cargo.toml
}

package() {
    cd "${pkgname}-${pkgver}" || exit

	install -Dm755 "compiler/target/release/${_appname}" "${pkgdir}/usr/bin/${_appname}"
	install -Dm755 "lsp/target/release/${_appname}-lsp" "${pkgdir}/usr/bin/${_appname}-lsp"
	install -Dm755 "${srcdir}/zora/target/release/zora" "${pkgdir}/usr/bin/zora"

	install -d "${pkgdir}/usr/share/${_appname}"
	cp -r "lib/std" "${pkgdir}/usr/share/${_appname}/std"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
