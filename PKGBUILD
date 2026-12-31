# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="citadel"
pkgver=0.9.1
pkgrel=1
# the previous AUR package of this name (Citadel/UX groupware) was at version 902
epoch=1
pkgdesc="Manage your ebook library without frustrations. Calibre compatible."
url="https://citadel.page"
_repo="https://github.com/everydaythingssoftware/citadel"
license=("MIT")
arch=("x86_64" "aarch64")
depends=("webkit2gtk-4.1" "gtk3" "hicolor-icon-theme")
makedepends=("bun" "cargo")
options=("!lto")
optdepends=("poppler: PDF covers")
source=("${pkgname}-${pkgver}.tar.gz::${_repo}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=("94000918bfd4cde436219a9b7f9b26b1949ac43f89984bab931a22d721a5d399ba66dc36201d1eedad944f59e2225c3696cdb48168b582da8b02922c978a1457")

prepare(){
 cd "${pkgname}-${pkgver}"
 export RUSTUP_TOOLCHAIN=stable
 bun install --frozen-lockfile
 cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build(){
 cd "${pkgname}-${pkgver}"
 export RUSTUP_TOOLCHAIN=stable
 export CARGO_TARGET_DIR="${srcdir}/${pkgname}-${pkgver}/target"
 # the tag keeps the previous version, upstream's release workflow bumps it
 # build front-end and back-end, limiting the targets to a .deb package
 bunx tauri build --bundles deb --config "{\"version\":\"${pkgver}\"}"
}

package(){
 cd "${pkgname}-${pkgver}"
 # use the files used to bundle the .deb package
 cp -r "target/release/bundle/deb/"*"/data/"* "${pkgdir}"
 install -D -m 644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
