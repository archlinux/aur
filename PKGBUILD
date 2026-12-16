# Copyright (c) 2026 Bryan C. Everly
# SPDX-License-Identifier: BSD-2-Clause
#
# restate's Arch Linux packages. scripts/build-arch.sh writes PKGBUILD from
# this, with the version from VERSION, the release's tarball beside it and
# its SHA-256, and builds it with makepkg; the release workflow builds it on
# Arch and installs, checks and removes it there first. The release's `aur`
# job pushes the same PKGBUILD, and its .SRCINFO, to the AUR, where makepkg
# downloads the tarball from the release instead: a file of the source's name
# beside the PKGBUILD is used as it is, so the local build downloads nothing.
#
# Maintainer: Bryan C. Everly <bryan@theeverlys.com>
pkgbase=restate
pkgname=(restate restate-proxy)
pkgver=5.6.0.10
pkgrel=1
pkgdesc="Record what makes a machine different from a fresh install"
arch=(x86_64 aarch64)
url="https://github.com/bceverly/restate"
license=('BSD-2-Clause' 'Apache-2.0')
# perl to build the pinned OpenSSL from its source, in the tarball: restate
# and restate-proxy link it statically (scripts/openssl.sh).
makedepends=(perl)
# The release attaches the packages alone; a debug package would be a third.
options=(!debug)
source=("$pkgbase-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgbase-$pkgver.tar.gz")
sha256sums=('8277253637ece9115e46f8ef08b03587c551a6662e62a09e4c3bb5403da672e8')

# The Makefile appends its own flags to makepkg's CFLAGS, which it exports.
build() {
	cd "$pkgbase-$pkgver"
	make build proxy VERSION="$pkgver"
}

# The unit tests: self-contained, and a few seconds.
check() {
	cd "$pkgbase-$pkgver"
	make test-unit VERSION="$pkgver"
}

# Arch's sbin is bin, so the programs go in /usr/bin. The hooks go where the
# program looks for them: libexec/restate/hooks beside the bin it runs from,
# /usr/libexec, which namcap calls non-standard and Arch tolerates.
# A template unit is never enabled or started by the package: there is no job
# until someone writes one.
package_restate() {
	# gpgv (gnupg) checks an image's signature, and restore refuses an image
	# whose signature it cannot check; restate runs gzip for every image, and
	# its hooks are sh scripts.
	depends=(glibc gnupg gzip sh)
	optdepends=('curl: fetch installers and the package baseline'
	            'pigz: compress on every core')
	cd "$pkgbase-$pkgver"
	make install-tree DESTDIR="$pkgdir" prefix=/usr sbindir=/usr/bin VERSION="$pkgver"
	install -d "$pkgdir"/usr/lib/systemd/system
	sed 's|@SBINDIR@|/usr/bin|' systemd/restate-job@.service.in \
		> "$pkgdir"/usr/lib/systemd/system/restate-job@.service
	install -m 0644 systemd/restate-job@.timer "$pkgdir"/usr/lib/systemd/system/
	install -Dm 0644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}

# restate-proxy, its grants' directory, its user (made by systemd-sysusers
# when the package goes in) and its service, neither enabled nor started: it
# needs a certificate, its key and a grant first. See restate-proxy(8).
package_restate-proxy() {
	pkgdesc="Serve restate repositories over HTTPS, append-only"
	# gzip, which it runs to read what a pack holds.
	depends=(glibc gzip)
	cd "$pkgbase-$pkgver"
	make install-proxy-tree DESTDIR="$pkgdir" prefix=/usr sbindir=/usr/bin VERSION="$pkgver"
	install -d "$pkgdir"/usr/lib/systemd/system
	sed 's|@SBINDIR@|/usr/bin|' systemd/restate-proxy.service.in \
		> "$pkgdir"/usr/lib/systemd/system/restate-proxy.service
	install -Dm 0644 systemd/restate-proxy.sysusers "$pkgdir"/usr/lib/sysusers.d/restate-proxy.conf
	install -Dm 0644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
