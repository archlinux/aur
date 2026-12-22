# Maintainer: chadsr <git at ross dot ch>

pkgname=openshell
pkgver=0.1.13 # renovate: datasource=github-releases depName=ai-openshell/openshell
pkgrel=1
pkgdesc="The safe, private runtime for autonomous AI agents."
arch=('x86_64' 'aarch64')
url='https://github.com/ai-openshell/openshell'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'z3' 'git')
makedepends=(
	'cargo'
	'cmake' # aws-lc-sys (TLS)
)
checkdepends=('openssh') # forward_ssh_command_overrides_user_multiplexing_and_forking
optdepends=(
	'bash-completion: bash completions'
	'openshelld: OpenShell desktop daemon'
	'openssh: ssh access and port forwarding'
	'xdg-utils: xdg-open'
)
provides=('openshell-prover')
conflicts=("$pkgname-bin" "$pkgname-git")
options=('!lto')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('a27d7f713b218a454ba644b355d9c204b281361cc6e1269dc1a723b9c28a5613ae4b2183c70034a92dfa166d381ccd3b5373a7c07bcad0dfb291ab38adacb0ac')

prepare() {
	cd "$pkgname-$pkgver"
	export RUSTC_WRAPPER=

	# stamp pkgver like the release pipeline; sync lock for --frozen
	sed -i "s/^version = \"0.0.0\"/version = \"$pkgver\"/" Cargo.toml
	grep -q "version = \"$pkgver\"" Cargo.toml || {
		echo "Cargo.toml version stamp failed" >&2
		return 1
	}
	sed -i "/^name = \"openshell-/{n;s/^version = \"0.0.0\"$/version = \"$pkgver\"/}" Cargo.lock

	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "$pkgname-$pkgver"
	export CARGO_TARGET_DIR=target
	export OPENSHELL_GIT_VERSION="$pkgver"
	export OPENSHELL_IMAGE_TAG="$pkgver"
	export GIT_CEILING_DIRECTORIES="$PWD" # prevent git-describing the enclosing repo
	export AWS_LC_SYS_USE_SYSTEM=0        # always build vendored aws-lc
	export RUSTC_WRAPPER=

	cargo build --frozen --release -p openshell-cli -p openshell-prover-cli

	# shell completions
	target/release/openshell completions bash >openshell.bash
	target/release/openshell completions zsh >_openshell
	target/release/openshell completions fish >openshell.fish
}

check() {
	cd "$pkgname-$pkgver"
	export CARGO_TARGET_DIR=target
	export OPENSHELL_GIT_VERSION="$pkgver"
	export OPENSHELL_IMAGE_TAG="$pkgver"
	export GIT_CEILING_DIRECTORIES="$PWD"
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	cargo test --frozen --lib -p openshell-cli

	local _bin
	for _bin in target/release/{openshell,openshell-prover}; do
		"$_bin" --version | grep -qF " $pkgver"
	done
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm0755 -t "$pkgdir/usr/bin/" target/release/openshell \
		target/release/openshell-prover

	install -Dm0644 openshell.bash "$pkgdir/usr/share/bash-completion/completions/openshell"
	install -Dm0644 _openshell "$pkgdir/usr/share/zsh/site-functions/_openshell"
	install -Dm0644 openshell.fish "$pkgdir/usr/share/fish/vendor_completions.d/openshell.fish"

	install -Dm0644 LICENSE THIRD-PARTY-NOTICES -t "$pkgdir/usr/share/licenses/$pkgname/"
}
