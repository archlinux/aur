# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=qtx-es
_gitname=brash
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="A shell wrapper with an inline command bar, themes and configurable prompts. Wraps bash, zsh or fish."

pkgver=0.1.64
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0' 'MIT')

makedepends=('cargo')

provides=("${_appname}")

options=('!lto' '!strip')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/${_gitversion}.tar.gz")
sha256sums=('0396fabcb661afc15de012aacc69c73caf116dfefdfd07b77164cde7b8d99e4a')


prepare() {
	cd "${pkgname}-${pkgver}" || exit

	cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
	cd "${pkgname}-${pkgver}" || exit

	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "${pkgname}-${pkgver}" || exit

	export CARGO_TARGET_DIR=target
	cargo test --frozen --release -- \
		--skip "ready::tests::a_line_is_run_as_in_a_shell_of_its_own" \
		--skip "highlight::tests::what_is_being_typed_is_not_wrong_yet" \
		--skip "tab_on_an_empty_line_takes_the_suggestion_without_running_it" \
		--skip "session::tests::the_shells_tell_their_environment_without_a_program"
}

package() {
	cd "${pkgname}-${pkgver}" || exit

	install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

	install -Dm644 GUIDE.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
	install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 LICENSE-* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
