# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname=stash-clipboard-bin
# v0.5.3 is tagged upstream but its release was published without any asset,
# so the newest release carrying a Linux binary is v0.5.2
pkgver=0.5.2
pkgrel=2
epoch=
pkgdesc="Wayland clipboard manager with fast persistent history and multi-media support"
arch=("x86_64" "aarch64")
url="https://github.com/notashelf/stash"
license=("MPL-2.0")
depends=(gcc-libs)
makedepends=(patchelf)
checkdepends=()
optdepends=(
	"wl-clipboard-rs: provides the wl-copy and wl-paste names as a drop-in for wl-clipboard"
	"pass: fetches the encryption passphrase for STASH_ENCRYPTION_PASSPHRASE_COMMAND"
)
provides=("stash-clipboard")
conflicts=("stash-clipboard")

# upstream publishes raw executables (no archive), built in a Nix sandbox, so
# the ELF interpreter points at a glibc that does not exist outside Nix
source_x86_64=("stash-linux-amd64::${url}/releases/download/v${pkgver}/stash-linux-amd64")
source_aarch64=("stash-linux-arm64::${url}/releases/download/v${pkgver}/stash-linux-arm64")

# the release assets carry no documentation, take it from the tagged sources;
# the renames keep makepkg from hashing this package's own 0BSD LICENSE instead
source=("stash-LICENSE::https://raw.githubusercontent.com/notashelf/stash/v${pkgver}/LICENSE")
source+=("stash-README.md::https://raw.githubusercontent.com/notashelf/stash/v${pkgver}/README.md")

sha256sums_x86_64=("7633532b9fc0900dfcb327bad1ea5d57b9efacc4e71a923e19023c41f089a05e")
sha256sums_aarch64=("9e9f4f90428558a29e16c252fb444e1f06291867fc59905da9bc080022a5ffe6")
sha256sums=("dc85005949e0479365d7828d938e0ecbe46990076ee90166f4c6f062c515ecae"
	"f32e417eea01de8c3de16ef7e84db1cc7883cc4f5867bcf585d10ffd9665464e")

package() {
	local binary=stash-linux-amd64
	local interpreter=/lib64/ld-linux-x86-64.so.2
	if [[ $CARCH == aarch64 ]]; then
		binary=stash-linux-arm64
		interpreter=/lib/ld-linux-aarch64.so.1
	fi

	install -Dm0755 "$srcdir/$binary" "$pkgdir/usr/bin/stash"
	# the RUNPATH still points at the Nix glibc and gcc-libc, remove it
	patchelf --set-interpreter "$interpreter" \
		--remove-rpath "$pkgdir/usr/bin/stash"

	install -Dm644 "$srcdir/stash-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "$srcdir/stash-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	# upstream dispatches on argv[0]: the wl-copy/stash-copy and wl-paste/stash-paste
	# names route to the built-in wl-clipboard-rs front ends. The wl-* names belong
	# to wl-clipboard and wl-clipboard-rs in Arch, so ship the namespaced links
	ln -s stash "${pkgdir}/usr/bin/stash-copy"
	ln -s stash "${pkgdir}/usr/bin/stash-paste"
}
