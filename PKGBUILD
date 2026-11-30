# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=vbcc
pkgver=0.9i.pre.20260111
pkgrel=1
pkgdesc='Portable and retargetable ISO C compiler'
arch=('x86_64')
url='http://www.compilers.de/vbcc.html'
license=('LicenseRef-vbcc')
depends=('glibc' 'vasm' 'vlink')

# Upstream has one unversioned tarball; the version is its file date.
source=("$pkgname-$pkgver.tar.gz::http://www.ibaug.de/vbcc/vbcc.tar.gz"
        'arm-regs-modified.patch'
        'bc16-no-fprs.patch'
        'falco16-use-libcall.patch'
        'fire16-fixes.patch')
sha256sums=('67e221062b50fb590613487ec2948a00db80552e061bbe348e6eaed5b33f0af8'
            '083f891c91c66dbea19fd4d50a4d03ef2f8f8a8511e69eba0fa3f3c5a7bf3b12'
            '515b3eba9eb19da06265a0f9173cff1076c8b5dabf3b868d84495ead242730fd'
            '28c0bac176cee51ce0136615cfeb63838053d07229f77128be601fa428e6ba32'
            '5e43472943281cddd51aa62e68f82dca3171dc9dd3183cabaa45c0e6ececeff9')

# bsdtar fails on hardlinks that point to themselves, so use GNU tar.
noextract=("$pkgname-$pkgver.tar.gz")

prepare() {
  tar -xzf "$pkgname-$pkgver.tar.gz"
  local p
  for p in *.patch; do
    patch -d vbcc -p1 -i "$srcdir/$p"
  done
}

build() {
  cd vbcc

  local target
  for target in machines/*; do
    target=${target##*/}
    case $target in
      # Not usable: bi386 predates the current backend interface,
      # dv is an unfinished stub and src is a template.
      bi386|dv|src) continue ;;
    esac

    # dtgen asks questions about host types; give the defaults.
    # Old backends need -fcommon and -fpermissive with new GCC.
    make -j1 TARGET="$target" "EMUL=yes '' |" \
      CC="gcc -std=c9x $CPPFLAGS $CFLAGS -fcommon -fpermissive -Wno-format-security -DHAVE_AOS4" \
      LDFLAGS="$LDFLAGS -lm"
  done
}

package() {
  cd vbcc
  install -Dm755 -t "$pkgdir/usr/bin" bin/v*
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  sed -n '/^@section Legal/,/^@end example/p' doc/vbcc.texi \
    > "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
