# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

format_version() {
    local input="$1"

    # Counts how many dots are in the string
    local dot_count="${input//[^.]/}"

    # If there are 3 dots (a.b.c.d), apply the beta transformation
    if [ "${#dot_count}" -ge 3 ]; then
        local prefix="${input%.*}"
        local suffix="${input##*.}"

        echo "v${prefix}-beta.${suffix}"
    else
        # Otherwise (like a.b.c), return the input unchanged
        echo "v${input}"
    fi
}

_gitauthor=MrDaveun
_gitname=Astatine
_appname=${_gitname,,}
pkgname=${_appname}
pkgdesc="Status Bar written in Rust"

pkgver=0.1.0.5
pkgrel=1
_gitversion=$(format_version "${pkgver}")

arch=('x86_64')
_barch=('linux-x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")

makedepends=('cargo')
depends=('glibc' 'libgcc' 'dbus')

options=('!lto' '!strip')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/${_gitversion}.tar.gz")
sha256sums=('ca4dce208cadb45149df5a088e2b58d340d0bb1cbd46ffbd26390e65235a291a')


prepare() {
	cd "${_gitname^}-${_gitversion#v}" || exit

	cargo update --precise "${pkgver}" --package "${_appname}"
	cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
	cd "${_gitname^}-${_gitversion#v}" || exit

	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "${_gitname^}-${_gitversion#v}" || exit

	export CARGO_TARGET_DIR=target
	cargo check --all-targets
	cargo test --frozen --release
}

package() {
	cd "${_gitname^}-${_gitversion#v}" || exit

	install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "config.example.toml" "${pkgdir}/usr/share/doc/${pkgname}/config/config.example.toml"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
