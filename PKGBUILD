# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=kftui
pkgname=$_pkgname-bin
pkgver=0.37.0 # renovate: datasource=github-releases depName=hcavarsan/kftray
pkgrel=1
pkgdesc="🦀 ⚡ kubectl port forward manager, with support for UDP and proxy connections through k8s clusters"
url="https://github.com/hcavarsan/kftray"
license=('GPL-3.0-only')
source_x86_64=(
  "$_pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/${_pkgname}_linux_amd64"
)
source_aarch64=(
  "$_pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/${_pkgname}_linux_arm64"
)
arch=('x86_64' 'aarch64')
sha512sums_x86_64=('ab94e88f0432233949b5089292744ebb31b78f978548eaeeb8984a46af8f5da2cafea95a3d2cbf60ff9488c4d8e7a5ca37a39f00c16e4dc6b20b4251f0e642e3')
sha512sums_aarch64=('9ae4c97d3c6f01c7441f29a2ad2336c06c17429249ff1b4b1b2e40b77b4bcb2a9f16db97643d694090a39ae2fe6314fed77a9766d82f605d250ca52fa19ac6db')
provides=("$_pkgname")
conflicts=("$_pkgname" "${_pkgname}-git")

package() {
  install -D -m 0755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
}

#vim: syntax=sh
