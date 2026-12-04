# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname="vellum-annotate-bin"
pkgver=2.0.0
pkgrel=1
epoch=
pkgdesc="Live screen annotation overlay for Wayland"
arch=("x86_64" "aarch64")
url="https://github.com/greyxp1/vellum"
license=("MIT" "ISC")
depends=('wayland' 'libxkbcommon' 'fontconfig' 'vulkan-icd-loader' 'gcc-libs')
makedepends=()
checkdepends=()
optdepends=()
provides=("vellum-annotate")
# the unrelated AUR package "vellum" ships its own /usr/bin/vellum
conflicts=("vellum-annotate" 'vellum')

# the release tarball already carries LICENSE, README.md, default-config.toml,
# the manual and the shell completions, so no separate download is needed
source=("vellum.service")
sha256sums=('26b34cdea49f98d028b8ada6d0386edbcc58bc54d041ec40fed3bdffc0cb86a5')
sha256sums_x86_64=('628b1e72718878b62193b232f44acb2ea7c4226c5db305b5f90b569399c7a48d')
sha256sums_aarch64=('9144ae2bb820c479862800de98ab34aae4ec5ff66b71e725c7c47abc613653a5')

source_x86_64=("vellum-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver}/vellum-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")

source_aarch64=("vellum-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver}/vellum-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")

package() {
	local triple
	case "$CARCH" in
		x86_64) triple=x86_64-unknown-linux-gnu ;;
		aarch64) triple=aarch64-unknown-linux-gnu ;;
	esac
	local dir="$srcdir/vellum-v${pkgver}-${triple}"

	install -Dm0755 "$dir/vellum" "$pkgdir/usr/bin/vellum"
	install -Dm644 "$srcdir/vellum.service" "$pkgdir/usr/lib/systemd/user/vellum.service"

	install -Dm644 "$dir/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "$dir/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "$dir/default-config.toml" "${pkgdir}/usr/share/doc/${pkgname}/default-config.toml"

	mkdir -p "$pkgdir/usr/share/man/man1"
	install -Dm644 "$dir"/share/man/man1/*.1 "$pkgdir/usr/share/man/man1/"
	install -Dm644 "$dir/share/shell-completions/vellum.bash" "$pkgdir/usr/share/bash-completion/completions/vellum"
	install -Dm644 "$dir/share/shell-completions/_vellum" "$pkgdir/usr/share/zsh/site-functions/_vellum"
	install -Dm644 "$dir/share/shell-completions/vellum.fish" "$pkgdir/usr/share/fish/vendor_completions.d/vellum.fish"
	install -Dm644 "$dir/share/shell-completions/vellum.nu" "$pkgdir/usr/share/nushell/vendor/autoload/vellum.nu"
	install -Dm644 "$dir/share/shell-completions/vellum.elv" "$pkgdir/usr/share/elvish/lib/vellum.elv"
}
