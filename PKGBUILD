# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname="vellum-annotate"
pkgver=2.0.0
pkgrel=1
epoch=
pkgdesc="Live screen annotation overlay for Wayland"
arch=("any")
url="https://github.com/greyxp1/vellum"
license=("MIT" "ISC")
depends=('wayland' 'libxkbcommon' 'fontconfig' 'vulkan-icd-loader' 'gcc-libs')
makedepends=('rust' 'pkgconf')
checkdepends=()
optdepends=()
# the unrelated AUR package "vellum" ships its own /usr/bin/vellum
conflicts=('vellum')

source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/v$pkgver.tar.gz"
	"vellum.service")
sha256sums=('b6c84e7f778b4b53aa78a0e535ea947fd97701c9432c66fbcacf77a243f417ea'
            '26b34cdea49f98d028b8ada6d0386edbcc58bc54d041ec40fed3bdffc0cb86a5')

build() {
	# the tag archive extracts to vellum-$pkgver, which is neither the package
	# name nor the crate name
	cd "$srcdir/vellum-$pkgver"
	CARGO_TARGET_DIR="$srcdir/vellum-$pkgver/target" CARGO_BUILD_TARGET_DIR="$srcdir/vellum-$pkgver/target" cargo build --release --locked
}

package() {
	cd "$srcdir/vellum-$pkgver"

	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/vellum"
	install -Dm644 "$srcdir/vellum.service" "$pkgdir/usr/lib/systemd/user/vellum.service"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 default-config.toml "${pkgdir}/usr/share/doc/${pkgname}/default-config.toml"

	# build.rs writes the manual and the shell completions into OUT_DIR
	local docs=()
	mapfile -t docs < <(find "target/release/build" -maxdepth 2 -type d -path '*/vellum-*/out' \
		-exec test -f '{}/completions/vellum.bash' ';' -print)
	if ((${#docs[@]} != 1)); then
		echo "expected exactly one Vellum documentation directory, found ${#docs[@]}" >&2
		return 1
	fi
	local out="${docs[0]}"

	mkdir -p "$pkgdir/usr/share/man/man1"
	install -Dm644 "$out"/man/*.1 "$pkgdir/usr/share/man/man1/"
	install -Dm644 "$out/completions/vellum.bash" "$pkgdir/usr/share/bash-completion/completions/vellum"
	install -Dm644 "$out/completions/_vellum" "$pkgdir/usr/share/zsh/site-functions/_vellum"
	install -Dm644 "$out/completions/vellum.fish" "$pkgdir/usr/share/fish/vendor_completions.d/vellum.fish"
	install -Dm644 "$out/completions/vellum.nu" "$pkgdir/usr/share/nushell/vendor/autoload/vellum.nu"
	install -Dm644 "$out/completions/vellum.elv" "$pkgdir/usr/share/elvish/lib/vellum.elv"
}
