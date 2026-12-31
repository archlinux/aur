# Maintainer: Xavier Francisco <echo moc.liamg@ocsicnarf.n.reivax | rev>

pkgname=fluxzy-bin
_pkgname=fluxzy
pkgver=1.40.125.57511
pkgrel=1
pkgdesc="Fully streamed MITM proxy to intercept, record and alter HTTP/1.1, H2, WebSocket and gRPC traffic (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/haga-rak/fluxzy.core"
license=('GPL-3.0-only')
# Self-contained .NET 10 publish: the runtime is bundled, but it still dlopens
# ICU (the process aborts at startup without it), OpenSSL and libstdc++.
# Its OpenSSL shim tries libssl.so.3 and older sonames only, never .so.4
# ("No usable version of libssl was found"), so it depends on the 3.x sonames:
# openssl-3 on Arch, openssl where that is still 3.x.
depends=('glibc' 'icu' 'libgcc' 'libstdc++' 'libcrypto.so=3-64' 'libssl.so=3-64')
optdepends=('libpcap: raw packet capture (-c/--include-dump, pcapng export)'
            'polkit: pkexec prompt used to elevate the fluxzynetcap capture helper'
            'libcap: getpcaps, used to detect already-granted capture capabilities')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!debug' '!strip')
source=("LICENSE-$pkgver.md::https://raw.githubusercontent.com/haga-rak/fluxzy.core/v$pkgver/src/Fluxzy/LICENSE.md")
# Release tarballs are flat (no top-level directory), so they are kept out of
# $srcdir and unpacked into their own subdirectory in prepare().
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/fluxzy-cli-$pkgver-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/fluxzy-cli-$pkgver-linux-arm64.tar.gz")
noextract=("$pkgname-$pkgver-$CARCH.tar.gz")
sha256sums=('7c1472911e95d77d49e02160933d8222fa187cac3599476f1c7d11983585445d')
sha256sums_x86_64=('c92b3d0a24603fc821f1eec1cdb58f7cf0550326ae426c5ab3d391193cb0741c')
sha256sums_aarch64=('bd2186412c517c8fc89387c6ac14a88d4c76bb5ea8cedc8ba01e510f2bacbd4d')

prepare() {
  rm -rf "$_pkgname"
  mkdir -p "$_pkgname"
  bsdtar -xf "$pkgname-$pkgver-$CARCH.tar.gz" -C "$_pkgname"
}

package() {
  local libdir="$pkgdir/usr/lib/$_pkgname"

  # Upstream ships nearly everything as 0744; normalise to 0644 and re-mark
  # the real executables. fluxzy resolves fluxzynetcap (the privileged capture
  # helper) from the location of its own DLL, so the helper must stay here.
  install -dm755 "$libdir"
  install -m644 "$_pkgname"/* "$libdir/"
  chmod 755 "$libdir"/{fluxzy,fluxzynetcap,createdump}

  install -dm755 "$pkgdir/usr/bin"
  ln -s "../lib/$_pkgname/fluxzy" "$pkgdir/usr/bin/fluxzy"

  install -Dm644 "LICENSE-$pkgver.md" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
