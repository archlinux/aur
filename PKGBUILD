# Maintainer: chadsr <git at ross dot ch>

pkgname=openshelld
pkgver=0.1.15 # renovate: datasource=github-releases depName=ai-openshell/packages
pkgrel=1
pkgdesc="OpenShell desktop drivers"
arch=('x86_64' 'aarch64')
url='https://github.com/ai-openshell/desktop'
license=('Apache-2.0')
depends=(
	'bzip2'
	'glibc'
	'libgcc'
	'sqlite'
	'z3'
	'zstd'
)
makedepends=(
	'cargo'
	'cmake' # aws-lc-sys (TLS)
	'go'
	'musl'
	'rust-musl'
)
optdepends=(
	'docker: Docker sandboxes'
	'e2fsprogs: VM sandboxes'
	'openshell-vm-kernel: VM sandboxes'
	'openshell: OpenShell CLI'
	'podman: Podman sandboxes'
	'sh: openshell-migrate'
)
provides=('openshell-migrate')
backup=('etc/openshell/gateway.toml')
options=('!lto')
install="$pkgname.install"
_umoci_ver=0.6.0 # renovate: datasource=github-releases depName=opencontainers/umoci
source=(
	"desktop-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
	"openshell-$pkgver.tar.gz::https://github.com/ai-openshell/openshell/archive/refs/tags/v$pkgver.tar.gz"
	"packages-$pkgver.tar.gz::https://github.com/ai-openshell/packages/archive/refs/tags/v$pkgver.tar.gz"
	"umoci-$_umoci_ver.tar.xz::https://github.com/opencontainers/umoci/releases/download/v$_umoci_ver/umoci.tar.xz"
	"umoci-$_umoci_ver.tar.xz.asc::https://github.com/opencontainers/umoci/releases/download/v$_umoci_ver/umoci.tar.xz.asc"
	"telemetry.conf"
)
validpgpkeys=(
	'C9C370B246B09F6DBCFC744C34401015D1D2D386' # https://raw.githubusercontent.com/opencontainers/umoci/refs/heads/main/umoci.keyring
)
b2sums=('24e476b5f1d812f3c33f14c60b116448d113c8b81a2808d992eeec428499c0e1ed0572eb11c2f9b079e5215d8d47d8a96c54f435a84f84cccf0a9da9fe2d6e62'
        'd0833b92644460b86d5c9cc00efadfaee25a9fd7c079076ef962c4c2617f4965189476ea6cc108cf7e3ee3c8a3abe6a3d39c75a737f0b2f3b8afb9750542abac'
        '8a01fe0cdba05e3e235c1f6ea02bf57d2f4879a7b142776dfe5a2a252309f1a2c2c13714c4c8964482014a1d3c227d5f51a3fc205f8c660ec85f1e5e28c549ef'
        '8329afc42d4211b43cb4857c85af8635dd9103f772985786a2658fdc808a7c3b0b0884b40188571ca5f9808578aa9a563386e7b7d8f7f0ce321d200c91d10b38'
        'SKIP'
        '39de2bbcb2895c7d9293c793386ad0db72008c3af59b1744360687a3abf3d621a536a28af214ab70346225fa4c0f2bf19d94e6a261b6bde5dcf4efe0643251e5')

prepare() {
	cd "openshell-$pkgver"
	export RUSTC_WRAPPER=
	local _host
	_host=$(rustc -vV | sed -n 's/host: //p')

	# stamp pkgver like the release pipeline; sync lock for --frozen
	sed -i "s/^version = \"0.0.0\"/version = \"$pkgver\"/" Cargo.toml
	grep -q "version = \"$pkgver\"" Cargo.toml || {
		echo "Cargo.toml version stamp failed" >&2
		return 1
	}
	sed -i "/^name = \"openshell-/{n;s/^version = \"0.0.0\"$/version = \"$pkgver\"/}" Cargo.lock

	cargo fetch --locked --target "$_host"
	cargo fetch --locked --target "$CARCH-unknown-linux-musl"

	cd "../desktop-$pkgver"
	cargo fetch --locked --target "$_host"
}

build() {
	cd "openshell-$pkgver"
	export CARGO_TARGET_DIR=target
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export OPENSHELL_GIT_VERSION="$pkgver"
	export OPENSHELL_IMAGE_TAG="$pkgver"
	export OPENSHELL_VM_RUNTIME_COMPRESSED_DIR="$srcdir/embed"
	export GIT_CEILING_DIRECTORIES="$PWD" # prevent git-describing the enclosing repo
	export AWS_LC_SYS_USE_SYSTEM=0        # always build vendored aws-lc
	export RUSTC_WRAPPER=
	export "CC_${CARCH}_unknown_linux_musl=musl-gcc"

	# openshelld embeds a static umoci, which runs inside the guest
	CGO_ENABLED=0 go build -C "../umoci-$_umoci_ver" -trimpath -mod=vendor -ldflags="-s -w" \
		-o "$PWD/target/release/umoci" ./cmd/umoci
	mkdir -p "$OPENSHELL_VM_RUNTIME_COMPRESSED_DIR"
	zstd -qc target/release/umoci >"$OPENSHELL_VM_RUNTIME_COMPRESSED_DIR/umoci.zst"

	cargo build --frozen --release -p openshell-sandbox --target "$CARCH-unknown-linux-musl"

	# no git for core's build.rs: it would override OPENSHELL_GIT_VERSION
	cd "../desktop-$pkgver"
	ZSTD_SYS_USE_PKG_CONFIG=1 GIT_DIR=/nonexistent \
		cargo build --frozen --release -p openshell-desktop --bin openshelld \
		--no-default-features --features defaults-without-telemetry
}

check() {
	cd "openshell-$pkgver"
	local _sandbox="target/$CARCH-unknown-linux-musl/release/openshell-sandbox"
	export CARGO_TARGET_DIR=target
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export OPENSHELL_GIT_VERSION="$pkgver"
	export OPENSHELL_IMAGE_TAG="$pkgver"
	export GIT_CEILING_DIRECTORIES="$PWD"
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	# the network broker tests pin timings that fail under parallel load
	cargo test --frozen --lib -p openshell-sandbox -- --skip network_broker
	cargo test --frozen --lib -p openshell-sandbox network_broker -- --test-threads=1

	# must be static linked (runs inside arbitrary images)
	local _info
	_info=$(readelf -ld "$_sandbox")
	[[ $_info != *INTERP* && $_info != *NEEDED* ]] || {
		echo "$_sandbox is not statically linked" >&2
		return 1
	}

	cd "../desktop-$pkgver"
	ZSTD_SYS_USE_PKG_CONFIG=1 GIT_DIR=/nonexistent \
		cargo test --frozen --lib -p openshell-desktop --no-default-features \
		--features defaults-without-telemetry

	local _bin
	for _bin in target/release/openshelld "../openshell-$pkgver/$_sandbox"; do
		"$_bin" --version | grep -qF " $pkgver"
	done
}

package() {
	cd "openshell-$pkgver"
	local _packaging="$srcdir/packages-$pkgver/deb/debian"

	install -Dm0755 -t "$pkgdir/usr/bin/" "../desktop-$pkgver/target/release/openshelld" \
		"$_packaging/openshell-migrate"
	install -Dm0755 "target/$CARCH-unknown-linux-musl/release/openshell-sandbox" \
		"$pkgdir/usr/lib/openshell/openshell-sandbox"
	install -Dm0644 "$_packaging/gateway.toml" "$pkgdir/etc/openshell/gateway.toml"
	install -Dm0644 "$_packaging/openshell.openshelld.user.service" \
		"$pkgdir/usr/lib/systemd/user/openshelld.service"

	install -Dm0644 ../telemetry.conf \
		"$pkgdir/usr/lib/systemd/user/openshelld.service.d/telemetry.conf"

	install -Dm0644 LICENSE THIRD-PARTY-NOTICES "../umoci-$_umoci_ver/COPYING" \
		-t "$pkgdir/usr/share/licenses/$pkgname/"
}
