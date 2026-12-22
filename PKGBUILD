# Maintainer: chadsr <git at ross dot ch>

pkgname=openshelld
pkgver=0.1.14pre.2 # renovate: datasource=custom.openshellPrerelease depName=ai-openshell/packages
pkgrel=2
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
_packages_rev=523a24c317c2c6dbfba69b7440a892292644f353 # TODO: drop once upstream tags each version
_umoci_ver=0.6.0
_pkgver=$(sed -E 's/^([0-9.]*[0-9])([a-z].*)$/\1-\2/' <<<"$pkgver")
source=(
	"desktop-$pkgver.tar.gz::$url/archive/refs/tags/v$_pkgver.tar.gz"
	"openshell-$_pkgver.tar.gz::https://github.com/ai-openshell/openshell/archive/refs/tags/v$_pkgver.tar.gz"
	"packages-$_packages_rev.tar.gz::https://github.com/ai-openshell/packages/archive/$_packages_rev.tar.gz"
	"umoci-$_umoci_ver.tar.xz::https://github.com/opencontainers/umoci/releases/download/v$_umoci_ver/umoci.tar.xz"
	"umoci-$_umoci_ver.tar.xz.asc::https://github.com/opencontainers/umoci/releases/download/v$_umoci_ver/umoci.tar.xz.asc"
	"telemetry.conf"
)
validpgpkeys=(
	'C9C370B246B09F6DBCFC744C34401015D1D2D386' # https://raw.githubusercontent.com/opencontainers/umoci/refs/heads/main/umoci.keyring
)
b2sums=('9011bbc1c09beb4076872d97fbbc176f973aec948f48de05762d885daf9ebda4f2c7c0f308e740cf013fd08d9249524c35a6a6dc0227ec0e213b2f8c93114f63'
        'e333131787d71e2e660b3f4af0c042dd0888204f6228f37c637519c453e6d29a9f0c66fe8924d4962669fcad5e8c60f4adff437c1bc679da6f01ac64bbeb3f9e'
        '33067604aa962c05748ba34fefc725c310b63ee0ce1e4428a8aad8b87c7a2aabe79aeed1c4a58f1f525d22cdd9778e354437187f6633af89bbfd64bd55d115c1'
        '8329afc42d4211b43cb4857c85af8635dd9103f772985786a2658fdc808a7c3b0b0884b40188571ca5f9808578aa9a563386e7b7d8f7f0ce321d200c91d10b38'
        'SKIP'
        '39de2bbcb2895c7d9293c793386ad0db72008c3af59b1744360687a3abf3d621a536a28af214ab70346225fa4c0f2bf19d94e6a261b6bde5dcf4efe0643251e5')

prepare() {
	cd "openshell-$_pkgver"
	export RUSTC_WRAPPER=
	local _host
	_host=$(rustc -vV | sed -n 's/host: //p')

	local _lock="$srcdir/packages-$_packages_rev/flake.lock" _ref="\"ref\": \"v$_pkgver\"" _pins
	_pins=$(
		grep -A1 -F "$_ref" "$_lock" | grep -cF -e '"repo": "desktop"' -e '"repo": "openshell"' || true
	)
	[[ $_pins == 2 ]] || {
		echo "ai-openshell/packages does not pin v$_pkgver" >&2
		return 1
	}

	# stamp pkgver like the release pipeline; sync lock for --frozen
	sed -i "s/^version = \"0.0.0\"/version = \"$_pkgver\"/" Cargo.toml
	grep -q "version = \"$_pkgver\"" Cargo.toml || {
		echo "Cargo.toml version stamp failed" >&2
		return 1
	}
	sed -i "/^name = \"openshell-/{n;s/^version = \"0.0.0\"$/version = \"$_pkgver\"/}" Cargo.lock

	cargo fetch --locked --target "$_host"
	cargo fetch --locked --target "$CARCH-unknown-linux-musl"

	cd "../desktop-$_pkgver"
	cargo fetch --locked --target "$_host"
}

build() {
	cd "openshell-$_pkgver"
	export CARGO_TARGET_DIR=target
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export OPENSHELL_GIT_VERSION="$_pkgver"
	export OPENSHELL_IMAGE_TAG="$_pkgver"
	export OPENSHELL_VM_RUNTIME_COMPRESSED_DIR="$srcdir/embed"
	export GIT_CEILING_DIRECTORIES="$PWD" # prevent git-describing the enclosing repo
	export AWS_LC_SYS_USE_SYSTEM=0        # always build vendored aws-lc
	export RUSTC_WRAPPER=
	export "CC_${CARCH}_unknown_linux_musl=musl-gcc"

	# openshelld embeds a host supervisor and a static umoci, which runs inside the guest
	CGO_ENABLED=0 go build -C "../umoci-$_umoci_ver" -trimpath -mod=vendor -ldflags="-s -w" \
		-o "$PWD/target/release/umoci" ./cmd/umoci
	cargo build --frozen --release -p openshell-supervisor --bin openshell-supervisor \
		--no-default-features --features defaults-without-telemetry
	mkdir -p "$OPENSHELL_VM_RUNTIME_COMPRESSED_DIR"
	local _bin
	for _bin in target/release/{openshell-supervisor,umoci}; do
		zstd -qc "$_bin" >"$OPENSHELL_VM_RUNTIME_COMPRESSED_DIR/${_bin##*/}.zst"
	done

	cargo build --frozen --release -p openshell-sandbox --target "$CARCH-unknown-linux-musl"

	# no git for core's build.rs: it would override OPENSHELL_GIT_VERSION
	cd "../desktop-$_pkgver"
	ZSTD_SYS_USE_PKG_CONFIG=1 GIT_DIR=/nonexistent \
		cargo build --frozen --release -p openshell-desktop --bin openshelld \
		--no-default-features --features defaults-without-telemetry
}

check() {
	cd "openshell-$_pkgver"
	local _sandbox="target/$CARCH-unknown-linux-musl/release/openshell-sandbox"
	export CARGO_TARGET_DIR=target
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export OPENSHELL_GIT_VERSION="$_pkgver"
	export OPENSHELL_IMAGE_TAG="$_pkgver"
	export GIT_CEILING_DIRECTORIES="$PWD"
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	cargo test --frozen --lib -p openshell-sandbox \
		-- --skip broker_refuses_socket_families_it_cannot_confine # fails due to seccomp profile EPERM vs EAFNOSUPPORT

	# must be static linked (runs inside arbitrary images)
	local _info
	_info=$(readelf -ld "$_sandbox")
	[[ $_info != *INTERP* && $_info != *NEEDED* ]] || {
		echo "$_sandbox is not statically linked" >&2
		return 1
	}

	cd "../desktop-$_pkgver"
	ZSTD_SYS_USE_PKG_CONFIG=1 GIT_DIR=/nonexistent \
		cargo test --frozen --lib -p openshell-desktop --no-default-features \
		--features defaults-without-telemetry

	local _bin
	for _bin in target/release/openshelld "../openshell-$_pkgver/$_sandbox"; do
		"$_bin" --version | grep -qF " $_pkgver"
	done
}

package() {
	cd "openshell-$_pkgver"
	local _packaging="$srcdir/packages-$_packages_rev/deb/debian"

	install -Dm0755 -t "$pkgdir/usr/bin/" "../desktop-$_pkgver/target/release/openshelld" \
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
