# Maintainer: BlackFuffey <fluffistical@gmail.com>

pkgname=(sable-web)
pkgver=26.12.5

# I'm choosing to download wasm-bindgen from github here because
# Each release requires a specific version of wasm-bindgen 
# (version-pinned in Cargo.lock). The package from official repo 
# isn't guaranteed to line up with the required ver 
# (and as of when I worked on the switch from mise to system 
# provided build deps, the package in repo was one release behind
# the pinned version). It would also mean older builds requiring 
# older releases will be broken.
# Overall this is unclean I agree, but it's way more reliable than
# the alternative
_wasmbgver=0.2.130

pkgrel=1
pkgdesc='A Matrix client built to enhance user experience'
url='https://git.sable.moe/SableClient/sable-next'
license=(AGPL-3.0)

arch=(any)

depends=()
makedepends=(nodejs pnpm rust-wasm binaryen)

source=(sable-${pkgver}.tar.gz::"${url}/archive/v${pkgver}.tar.gz")
sha512sums=('9b971aae927b4a0e802397c02ab6610258478bad6849cf56e553455059f06f61061977a457e7a75c91f6105f915bc06fc9b4eed1e822164f51b10b6a9b236c68')

source_x86_64=("https://github.com/wasm-bindgen/wasm-bindgen/releases/download/${_wasmbgver}/wasm-bindgen-${_wasmbgver}-x86_64-unknown-linux-musl.tar.gz")
sha512sums_x86_64=('5fcdbd31c08cd402e6fa83780a59ec707618846e45439affd8b70a99c4a624a55167c67a56f9a920064cdd8cc98e7e8d584a03b56d2f0d5a16280f1641257f33')

source_aarch64=("https://github.com/wasm-bindgen/wasm-bindgen/releases/download/${_wasmbgver}/wasm-bindgen-${_wasmbgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_aarch64=('99ffc93ce80081b91632e2b539b782821a8f3439ab0fddc645287462b2f55d3d')

source_riscv64=("https://github.com/wasm-bindgen/wasm-bindgen/releases/download/${_wasmbgver}/wasm-bindgen-${_wasmbgver}-riscv64gc-unknown-linux-gnu.tar.gz")
sha256sums_riscv64=("9dd728c7be3484577b33015967e2636553e27c58b879cb687902f3e2080c9493")

prepare() {
        cd "${srcdir}"/"sable-next"

        # initing git repo here because something that
        # pnpm installs will traverse upward to look for
        # the first .git and put a hook in there. This 
        # way it installs the hook into the temporary 
        # repo instead of PKGBUILD's repo 
        git init

        pnpm install
}

build() {
        local arch="$(uname -m)"
        local libc="$([ "$arch" = "riscv64" ] && echo "gnu" || echo "musl")"
        export PATH="$(realpath "wasm-bindgen-${_wasmbgver}-${arch}-unknown-linux-${libc}"):$PATH"}
    
        # System configured flags may break stuff since
        # we aren't compiling to a native target here
        export CFLAGS=""
        export CXXFLAGS=""

	cd "sable-next"
        pnpm build
}

package() {
	backup=('etc/webapps/sable/config.json')
	cd "sable-next"
	install -d "$pkgdir/usr/share/webapps/sable"
	cp -r dist/* "$pkgdir/usr/share/webapps/sable"
	install -d "$pkgdir/etc/webapps/sable"
	mv "${pkgdir}/usr/share/webapps/sable/config.json" \
		"${pkgdir}/etc/webapps/sable/config.json"
	ln -sfr "${pkgdir}/etc/webapps/sable/config.json" \
		"${pkgdir}/usr/share/webapps/sable/config.json"
}
