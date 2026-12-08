# Maintainer: colibrisec <noreply@colibrisec.dev>
#
# This file is a template: CI (.github/workflows/release.yml, job
# aur-render) fills in the pkgver and sha256sums placeholders below with
# the release version and real checksums before every push to
# aur.archlinux.org/ojo-bin.git. Don't hand-edit pkgver/sha256sums here
# -- edit the placeholders and let CI fill them in.
pkgname=ojo-bin
pkgver=0.5.3
pkgrel=1
pkgdesc="Security scanner for dependencies, secrets, misconfiguration, and code (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/colibrisec/ojo"
license=('GPL-2.0-only')
provides=('ojo')
conflicts=('ojo')
options=('!strip' '!debug')
source_x86_64=("ojo-$pkgver-x86_64::https://github.com/colibrisec/ojo/releases/download/v$pkgver/ojo_v${pkgver}_linux_amd64")
source_aarch64=("ojo-$pkgver-aarch64::https://github.com/colibrisec/ojo/releases/download/v$pkgver/ojo_v${pkgver}_linux_arm64")
sha256sums_x86_64=('7c737c1e4251c2a9588a933d87542688f40675d12e45f8a4f34f035e6a5f8a87')
sha256sums_aarch64=('17c7b52094d23c6b2d0ff9efb5735c6b1408712919cc92eab01507532f7f2bae')

package() {
  install -Dm755 "ojo-$pkgver-$CARCH" "$pkgdir/usr/bin/ojo"
}
