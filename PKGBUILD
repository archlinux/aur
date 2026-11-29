# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Amolith <amolith@secluded.site>

# Override download agent to bypass strict user-agent blocking
DLAGENTS=('http::/usr/bin/curl -qgb "" -fLC - --retry 3 --retry-delay 3 --user-agent "PKGBUILD" -o %o %u'
          'https::/usr/bin/curl -qgb "" -fLC - --retry 3 --retry-delay 3 --user-agent "PKGBUILD" -o %o %u')

pkgauthor=aleyan
pkgname=dela
pkgver=0.0.6
pkgrel=1
pkgdesc='A task runner that delegates the work to other tools'

url='https://github.com/aleyan/dela'
arch=('x86_64' 'aarch64')
license=('MIT')

conflicts=('dela-git')

makedepends=('cargo')
depends=('glibc' 'gcc-libs')

source=("${pkgname}-${pkgver}.crate::https://crates.io/api/v1/crates/${pkgname}/${pkgver}/download")
b2sums=('65872d3adf4ac06efde03bbd0930781478b7f5e124760b5777de1ea377212ebc10ad956c5d128651e92b5b5b3ab40bbaa755fb7979519ce61db5b83105cf53e2')


prepare() {
	cd "${srcdir}/${pkgname}-${pkgver}" || exit

	cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
	cd "${srcdir}/${pkgname}-${pkgver}" || exit

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --release --all-features
}

check() {
	cd "${srcdir}/${pkgname}-${pkgver}" || exit

	export RUSTUP_TOOLCHAIN=stable
	cargo test --all-features -- \
		--skip "task_discovery::tests::test_discover_docker_compose_tasks"
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}" || exit

	install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
