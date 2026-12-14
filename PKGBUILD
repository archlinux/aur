# Maintainer: Vincent Bernardoff <vb@luminar.eu.org>
pkgname=tpmpasskey
pkgver=0.5.0
pkgrel=1
pkgdesc='Software FIDO2 security key: passkeys in the TPM, approved by fingerprint'
arch=(x86_64 aarch64)
url='https://github.com/vbmithr/tpmpasskey'
license=('ISC')
depends=(glibc systemd-libs openssl tpm2-tss fprintd polkit)
makedepends=(meson systemd)
optdepends=('mako: show which site asks (or any notification server)')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7ee1616b2a66aa2154708b0cfbffd686e1a0f6844890e81f705a65cea09a108d')

build() {
	# A newer compiler's warnings must not break the build.
	arch-meson "$pkgname-$pkgver" build -D werror=false
	meson compile -C build
}

check() {
	meson test -C build --print-errorlogs
}

package() {
	meson install -C build --destdir "$pkgdir"
	install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
