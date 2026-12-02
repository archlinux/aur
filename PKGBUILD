# Maintainer: chadsr <git at ross dot ch>

pkgname=openshell
pkgver=0.1.11 # renovate: datasource=github-releases depName=ai-openshell/openshell
pkgrel=2
pkgdesc="The safe, private runtime for autonomous AI agents."
arch=('x86_64' 'aarch64')
url='https://github.com/ai-openshell/openshell'
license=('Apache-2.0')
install="$pkgname.install"
depends=('z3' 'sqlite' 'git')
makedepends=(
	'cargo'
	'cmake'  # aws-lc-sys (TLS)
	'pandoc' # man pages
)
checkdepends=('openssh') # forward_ssh_command_overrides_user_multiplexing_and_forking
optdepends=(
	'bash-completion: bash completions'
	'docker: compute driver'
	'podman: compute driver'
	'openssh: ssh access and port forwarding'
)
conflicts=("$pkgname-bin" "$pkgname-git")
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('07904a0360aec554f14b15ea455cb06ef7788806d9e041396b3139f6ab4325e7942ac8b443002c1a94fa14a11fb8ca4b993a964451b21c3d94577d186e0e0b9d')

prepare() {
	cd "$pkgname-$pkgver"
	export RUSTC_WRAPPER=

	# stamp pkgver like openshell.spec; sync lock for --frozen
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
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export OPENSHELL_GIT_VERSION="$pkgver"
	export OPENSHELL_IMAGE_TAG="$pkgver"
	export GIT_CEILING_DIRECTORIES="$PWD" # prevent git-describing the enclosing repo
	export AWS_LC_SYS_USE_SYSTEM=0        # always build vendored aws-lc
	export RUSTC_WRAPPER=

	# telemetry-free gateway; separate build to avoid telemetry via feature unification
	cargo build --frozen --release -p openshell-gateway \
		--no-default-features --features defaults-without-telemetry

	cargo build --frozen --release --no-default-features \
		-p openshell-cli \
		-p openshell-prover-cli \
		-p openshell-driver-docker \
		-p openshell-driver-podman

	# man pages (markdown -> roff)
	pandoc -s -t man deploy/man/openshell.1.md -o openshell.1
	pandoc -s -t man deploy/man/openshell-gateway.8.md -o openshell-gateway.8

	# shell completions
	target/release/openshell completions bash >openshell.bash
	target/release/openshell completions zsh >_openshell
	target/release/openshell completions fish >openshell.fish
}

check() {
	cd "$pkgname-$pkgver"
	export CARGO_TARGET_DIR=target
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export OPENSHELL_GIT_VERSION="$pkgver"
	export OPENSHELL_IMAGE_TAG="$pkgver"
	export GIT_CEILING_DIRECTORIES="$PWD"
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	cargo test --frozen --lib -p openshell-gateway \
		--no-default-features --features defaults-without-telemetry

	cargo test --frozen --lib --no-default-features \
		-p openshell-cli \
		-p openshell-prover-cli
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm0755 target/release/openshell -t "$pkgdir/usr/bin/"
	install -Dm0755 target/release/openshell-prover -t "$pkgdir/usr/bin/"

	# the gateway finds its drivers next to its own executable
	install -Dm0755 target/release/openshell-gateway -t "$pkgdir/usr/lib/$pkgname/"
	install -Dm0755 target/release/openshell-driver-docker -t "$pkgdir/usr/lib/$pkgname/"
	install -Dm0755 target/release/openshell-driver-podman -t "$pkgdir/usr/lib/$pkgname/"
	ln -s ../lib/$pkgname/openshell-gateway "$pkgdir/usr/bin/openshell-gateway"

	install -Dm0644 deploy/deb/openshell-gateway.service \
		"$pkgdir/usr/lib/systemd/user/openshell-gateway.service"

	install -Dm0644 deploy/rpm/gateway.toml.default \
		"$pkgdir/usr/share/openshell-gateway/gateway.toml.default"

	install -Dm0644 deploy/rpm/QUICKSTART.md \
		"$pkgdir/usr/share/doc/openshell-gateway/QUICKSTART.md"
	install -Dm0644 deploy/rpm/CONFIGURATION.md \
		"$pkgdir/usr/share/doc/openshell-gateway/CONFIGURATION.md"
	install -Dm0644 deploy/rpm/TROUBLESHOOTING.md \
		"$pkgdir/usr/share/doc/openshell-gateway/TROUBLESHOOTING.md"

	install -Dm0644 openshell.1 "$pkgdir/usr/share/man/man1/openshell.1"
	install -Dm0644 openshell-gateway.8 "$pkgdir/usr/share/man/man8/openshell-gateway.8"

	install -Dm0644 openshell.bash "$pkgdir/usr/share/bash-completion/completions/openshell"
	install -Dm0644 _openshell "$pkgdir/usr/share/zsh/site-functions/_openshell"
	install -Dm0644 openshell.fish "$pkgdir/usr/share/fish/vendor_completions.d/openshell.fish"

	install -Dm0644 LICENSE THIRD-PARTY-NOTICES -t "$pkgdir/usr/share/licenses/$pkgname/"
}
