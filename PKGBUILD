# Maintainer: BlackFuffey <fluffistical@gmail.com>

pkgname=(sable-web)
pkgver=26.12.3
_wasmbgver=0.2.130
pkgrel=1
pkgdesc='A Matrix client built to enhance user experience'
url='https://git.sable.moe/SableClient/sable-next'
license=(AGPL-3.0)

arch=(any)

depends=()
makedepends=(nodejs pnpm rust-wasm binaryen)

source=(sable-${pkgver}.tar.gz::"${url}/archive/v${pkgver}.tar.gz")
sha512sums=('727f43bfcc722c6770fd7dbbe0012297c5278a817021ce7c121b01fd52ff7f3c00a111fc6ab0d489df8aa170a34e5d9758e2ea92059148d7f0541572c0761c9d')

source_x86_64=("https://github.com/wasm-bindgen/wasm-bindgen/releases/download/${_wasmbgver}/wasm-bindgen-${_wasmbgver}-x86_64-unknown-linux-musl.tar.gz")
sha512sums_x86_64=('5fcdbd31c08cd402e6fa83780a59ec707618846e45439affd8b70a99c4a624a55167c67a56f9a920064cdd8cc98e7e8d584a03b56d2f0d5a16280f1641257f33')

source_aarch64=("https://github.com/wasm-bindgen/wasm-bindgen/releases/download/${_wasmbgver}/wasm-bindgen-${_wasmbgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_aarch64=('99ffc93ce80081b91632e2b539b782821a8f3439ab0fddc645287462b2f55d3d')

source_riscv64=("https://github.com/wasm-bindgen/wasm-bindgen/releases/download/${_wasmbgver}/wasm-bindgen-${_wasmbgver}-riscv64gc-unknown-linux-gnu.tar.gz")
sha256sums_riscv64=("9dd728c7be3484577b33015967e2636553e27c58b879cb687902f3e2080c9493")

prepare() {
        cd "${srcdir}"/"sable-next"

        git init

        pnpm install
}

build() {
        export PATH="$(realpath "wasm-bindgen-${_wasmbgver}-$(uname -m)-unknown-linux-musl"):$PATH"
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
