# Maintainer: Scott <158021536+nathawatc@users.noreply.github.com>
# Contributor: jakka <jakka@jakka.su>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=pass-secret-service
pkgver=0.7.2
pkgrel=1
pkgdesc="An org.freedesktop.secrets provider with a pass backend"
arch=('x86_64' 'aarch64')
url="https://github.com/grimsteel/pass-secret-service"
license=('GPL-3.0-only')
depends=('dbus' 'glibc' 'libgcc' 'pass')
makedepends=('cargo')
provides=('org.freedesktop.secrets')
conflicts=('pass-secret-service-bin' 'pass-secret-service-git' 'gnome-keyring')

_tag=v${pkgver}

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
b2sums=('a81b59abda7fe65624c76e3b8b0a1d69f317ae0a2d4327963935559ce98f37bc2a7edf2572777fe06f8715410280206ecd9dee739a862bb60d528a6a130e4824')

prepare() {
	cd "${pkgname}-${pkgver}"

	cargo fetch --locked
}

build() {
	cd "${pkgname}-${pkgver}"

	cargo build --frozen --release --target-dir target
}

check() {
	cd "${pkgname}-${pkgver}"

	cargo test --frozen --release --target-dir target
}

package() {
	cd "${pkgname}-${pkgver}"

	install -Dm755 target/release/pass-secret-service \
		"${pkgdir}/usr/bin/pass-secret-service"

	install -Dm644 systemd/org.freedesktop.secrets.service \
		"${pkgdir}/usr/share/dbus-1/services/org.freedesktop.secrets.service"

	install -Dm644 systemd/pass-secret-service.service \
		"${pkgdir}/usr/lib/systemd/user/pass-secret-service.service"

	install -Dm644 README.md \
		"${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
