# Maintainer: Taxin <186607085+taxin404 at users dot noreply dot github dot com>

_pkgname=rscode
_arch=x64
if [[ $CARCH == aarch64 ]]; then
  _arch=arm64
fi

pkgname="$_pkgname-bin"
pkgver=1.150.0.1
pkgrel=1
pkgdesc="Visual Studio Code rebuilt as a native Rust app on GPUI (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/rokartur/rscode"
license=('Apache-2.0')
depends=('glibc'
         'gcc-libs'
         'glib2'
         'gtk3'
         'webkit2gtk-4.1'
         'cairo'
         # the binary links libssl.so.3/libcrypto.so.3, while the current
         # `openssl` package is OpenSSL 4 (libssl.so.4); ask for the ABI itself
         'libssl.so=3-64'
         'libcrypto.so=3-64'
         'libxkbcommon'
         'libxkbcommon-x11'
         'libxcb'
         'sqlite')
optdepends=('xdg-utils: open links in the default browser')
provides=("$_pkgname")
# Upstream ships an unstripped binary and its own bundled Bun runtime; leave both alone.
# !debug: there is nothing to build here, so no debug symbols or /usr/src/debug tree.
options=('!strip' '!debug')
source_x86_64=("$pkgname-$pkgver-linux-x64.tar.gz::https://github.com/rokartur/rscode/releases/download/v$pkgver/RSCode-$pkgver-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-linux-arm64.tar.gz::https://github.com/rokartur/rscode/releases/download/v$pkgver/RSCode-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('22b06ee8439a5302f0fd0e7e865535c5b340b463c90899e2a5ec73a74c372efc')
sha256sums_aarch64=('8c84281e172039b096a58eb87115289d62a23ffa6025e31fa01688513aa78c36')

package() {
  local _srcdir="$srcdir/RSCode-linux-$_arch"

  install -d "$pkgdir/usr/lib/$_pkgname"
  cp -a "$_srcdir/." "$pkgdir/usr/lib/$_pkgname/"

  # The archive ships VS Code's shell wrapper as bin/rscode, which execs
  # resources/app/out/cli.js. That file is not part of this archive, so the
  # wrapper cannot work. Drop it and launch the real binary instead.
  rm -f "$pkgdir/usr/lib/$_pkgname/bin/$_pkgname"
  rmdir "$pkgdir/usr/lib/$_pkgname/bin"

  # the payload's own copy is redundant now that the working one is installed below
  rm -f "$pkgdir/usr/lib/$_pkgname/com.rokartur.rscode.desktop"

  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

  install -Dm644 "$_srcdir/com.rokartur.rscode.desktop" \
    "$pkgdir/usr/share/applications/com.rokartur.rscode.desktop"
  install -Dm644 "$_srcdir/$_pkgname.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"

  # Apache-2.0 text lives in /usr/share/licenses/spdx, but upstream's NOTICE for
  # the VS Code (MIT) code it derives from must ship with the package
  install -Dm644 "$_srcdir/resources/app/NOTICE.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/NOTICE.txt"
}
