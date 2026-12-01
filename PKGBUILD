# Maintainer: squash0r4ng3 <85198492+squash0r4ng3@users.noreply.github.com>
# Experimental package; update maintainer identity before AUR submission.
pkgname=libfprint-elan3125-sigfm
pkgver=0.5.0beta
pkgrel=2
pkgdesc='Experimental native touch fingerprint support for ELAN70A1 / 04F3:3125 (private libfprint SIGFM build)'
arch=('x86_64')
url='https://github.com/squash0r4ng3/libfprint-elan3125-sigfm'
license=('LGPL-2.1-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'glib2' 'libgusb' 'libgudev' 'opencv>=5' 'libfprint' 'fprintd')
makedepends=('meson' 'ninja' 'pkgconf' 'glib2-devel' 'doctest' 'git')
checkdepends=('cairo')
options=('!lto' '!debug')
source=("S435EA-touch-v0.5-source.tar.gz::${url}/releases/download/v0.5.0-beta/S435EA-touch-v0.5-source.tar.gz"
        'S435EA-ELAN3125-touch-v0.5-working.patch'
        'elan.conf'
        'elan-fingerprint.conf'
        'README.md'
        'CHANGELOG.md'
        'PLASMA-LOGIN.md'
        'SECURITY.md')
noextract=('S435EA-touch-v0.5-source.tar.gz')
sha256sums=('4eaa52aa18b8fe202c9c32153f45101f11e9a3b5768ea352ad0cb707bc4bb035'
            '60803832798066029f6d86952749f5cc3aa7b38530d74562ad8f45d2343c01aa'
            '4b4472bab6f9c6b8e50496e4ffc8c5fc6841f6b850f9b8106f7b1edbc8b78679'
            'a3daf21c052b949dc93aa4bb13ac0c8ad4680ebd1312848492e54aff32a4e973'
            'ec5746840d0166f321251ac50fa1de4ac218b0a02ccee1a2178eabf70f30d40b'
            '5023e672d932108d75f557ff5c1a9316fcf1ceef936089c0a7ee2e4b71806c61'
            'b9ecd2dc11e1e2940167e65f4c0eaa8ff246800215c816ecaa78a448571cf17c'
            'c74f9858d0915a037da5606c5a023256b020c5989d6373150f3e50c1f2a79a25')

prepare() {
  mkdir -p "$srcdir/elan3125-source"
  bsdtar -xf "$srcdir/S435EA-touch-v0.5-source.tar.gz" -C "$srcdir/elan3125-source"
  cd "$srcdir/elan3125-source"
  # The snapshot is already patched. Verify, do not apply the patch twice.
  git apply --reverse --check "$srcdir/S435EA-ELAN3125-touch-v0.5-working.patch"
}

build() {
  cd "$srcdir/elan3125-source"
  meson setup build --prefix=/opt/libfprint-elan3125-sigfm --libdir=lib \
    --wrap-mode=nodownload -Ddrivers=elanspi -Dintrospection=false \
    -Dudev_rules=disabled -Dudev_hwdb=disabled -Dgtk-examples=false -Ddoc=false
  meson compile -C build
}

check() {
  cd "$srcdir/elan3125-source"
  ./build/libfprint/sigfm/sigfm-tests
  meson test -C build --print-errorlogs
}

package() {
  cd "$srcdir/elan3125-source"
  local _libdir="$pkgdir/opt/libfprint-elan3125-sigfm/lib"
  # Install only the runtime library; no headers, pkg-config or system files.
  install -Dm755 build/libfprint/libfprint-2.so.2.0.0 "$_libdir/libfprint-2.so.2.0.0"
  ln -s libfprint-2.so.2.0.0 "$_libdir/libfprint-2.so.2"
  ln -s libfprint-2.so.2 "$_libdir/libfprint-2.so"
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm644 AUTHORS "$pkgdir/usr/share/doc/$pkgname/AUTHORS"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/PLASMA-LOGIN.md" "$pkgdir/usr/share/doc/$pkgname/PLASMA-LOGIN.md"
  install -Dm644 "$srcdir/SECURITY.md" "$pkgdir/usr/share/doc/$pkgname/SECURITY.md"
  install -Dm644 "$srcdir/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
  install -Dm644 "$srcdir/elan.conf" "$pkgdir/usr/share/$pkgname/elan.conf"
  install -Dm644 "$srcdir/elan-fingerprint.conf" "$pkgdir/usr/share/$pkgname/elan-fingerprint.conf"
}
