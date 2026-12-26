pkgname=magika

_gitver=tag=cli/v2.0.0-rc.1
pkgver=2.0.0rc.1
pkgrel=1

pkgdesc='Fast and accurate AI powered file content types detection'
url="https://github.com/google/$pkgname"

arch=(x86_64 aarch64)
license=(Apache-2.0)

depends=(glibc libgcc)
makedepends=(git cargo)

conflicts=(magika-cli)
provides=(magika-cli)

source=("git+$url.git#$_gitver")
sha256sums=('6b7b6661a25981ceca0f4a34b676215c2587262248db82fc5d2fe00820c01ee3')

prepare() {
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')" --manifest-path "$pkgname/rust/cli/Cargo.toml"
}

pkgver() {
    git -C "$pkgname" describe --tags --match 'cli/v[0-9]*' | sed -E 's,^cli/v([0-9.]+)(-([[:alpha:]]))?,\1\3,;  s,-,+,g'
}

build() {
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features --manifest-path "$pkgname/rust/cli/Cargo.toml"
}

package() {
	install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" "$pkgname/LICENSE"
	install -Dm755 -t "$pkgdir/usr/bin" "target/release/$pkgname"
}
