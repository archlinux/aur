# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname="vellum-annotate-git"
pkgver=1.0.0.r10.g535647d
pkgrel=3
epoch=
pkgdesc="Live screen annotation overlay for Wayland"
arch=("any")
url="https://github.com/greyxp1/vellum"
license=("MIT" "ISC")
depends=('wayland' 'libxkbcommon' 'fontconfig' 'vulkan-icd-loader' 'gcc-libs')
makedepends=('git' 'rust' 'pkgconf')
checkdepends=()
optdepends=()
provides=("vellum-annotate")
# the unrelated AUR package "vellum" ships its own /usr/bin/vellum
conflicts=("vellum-annotate" 'vellum')

source=("$pkgname::git+${url}.git"
        "vellum.service")
sha256sums=("SKIP"
            "26b34cdea49f98d028b8ada6d0386edbcc58bc54d041ec40fed3bdffc0cb86a5")

pkgver() {
	cd "$pkgname"
	# cutting off 'v' prefix that presents in the git tag
	# upstream tags releases lightly, so --tags is required for git describe
	# to see them; it otherwise falls back to the last annotated tag
	git describe --tags --long --abbrev=7 --dirty |
		sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cd "$pkgname"
	CARGO_TARGET_DIR="$srcdir/vellum-$pkgver/target" CARGO_BUILD_TARGET_DIR="$srcdir/vellum-$pkgver/target" cargo build --release --locked
}

package() {
	cd "$pkgname"

	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/vellum"
	install -Dm644 "$srcdir/vellum.service" "$pkgdir/usr/lib/systemd/user/vellum.service"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 default-config.toml "${pkgdir}/usr/share/doc/${pkgname}/default-config.toml"

	# build.rs writes the manual and the shell completions into OUT_DIR
	local docs=()
	mapfile -t docs < <(find "target/release/build" -maxdepth 2 -type d -path '*/vellum-*/out' \
		-exec test -f '{}/completions/vellum.bash' ';' -print)
	if (( ${#docs[@]} != 1 )); then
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
