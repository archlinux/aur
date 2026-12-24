# Maintainer: Trumpetrespas <milesward2004 [at] gmail [dot] com>
pkgname=dvdoc
_name="${pkgname}s"
pkgver=0.6.0
pkgrel=1
pkgdesc="A simple cli documentation program that utilizes the documentation you already have"
arch=('x86_64' 'aarch64')
url="https://github.com/mward25/$_name"
license=('GPL-3.0-or-later')
groups=()
depends=(
	'glibc'
	'libgcc'
	'libcrypto-awslc'
	'sqlite'
	'zstd'
	'brotli'
	'httrack'
	'electron45'
)
makedepends=('cargo' 'clang' 'imagemagick')
source=("$_name-$pkgver.tar.gz::https://github.com/mward25/$_name/archive/refs/tags/v${pkgver}.tar.gz"
	"dvdoc-gui.sh"
	"dvdoc-gui.desktop")
sha256sums=('b5baa8aa8c4ff8bfd1f1fdc3c6918dc3c168d9fd0bbccc0bfdb9fe3d1625c7a5'
            '87dbc2877dae745388532dc3ade1fb25fdf0aff986edc2da889ee7b374e5e03d'
            'b2ef759ca12c3a74e15e78c3aa351cf0039fb76510cc0127f1da06aa00799db3')
_src_env() {
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	export HTTRACK_SYS_SKIP_BUILD=1
}

_ensure_local_nvm() {
	which nvm >/dev/null 2>&1 && nvm deactivate && nvm unload
	export NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
}

prepare() {
	# CLI
	_src_env
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable

	cargo fetch --locked --target host-tuple

	# GUI
	_ensure_local_nvm
	cd gui/dvdocs-gui/
	npm install
}
build() {
	# CLI
	_src_env
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	unset CFLAGS CXXFLAGS LDFLAGS
	cargo build --release --offline --manifest-path ./Cargo.toml

	# GUI
	_ensure_local_nvm
	cd gui/dvdocs-gui/
	npm install
	npm run package
}

package() {
	_src_env
	cd "$_name-$pkgver"
	install -vDm 755 "target/release/dvdoc" "$pkgdir/usr/bin/dvdoc"

	# Install Icons
	for i in 16 32 48 64 128 256 512 1024; do
		install -dm755 "${pkgdir}/usr/share/icons/hicolor/${i}x${i}/apps"
		magick icon.svg -resize "${i}x${i}" "${pkgdir}/usr/share/icons/hicolor/${i}x${i}/apps/dvdoc.png"
	done

	# GUI
	cd gui/dvdocs-gui/
	install -Dm644 out/dvdoc-gui-linux-x64/resources/app.asar -t "${pkgdir}/usr/lib/dvdoc/"
	install -Dm755 "${srcdir}/dvdoc-gui.sh" "${pkgdir}/usr/bin/dvdoc-gui"
	install -Dm644 "${srcdir}/dvdoc-gui.desktop" -t "${pkgdir}/usr/share/applications"
}
