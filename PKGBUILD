# Maintainer: Oleksandr Hrynchuk from Ukraine

pkgname=cnijfilter2-g3010
pkgver=5.60
pkgrel=4
pkgdesc='Canon PIXMA G3010/G4010 printer driver (G3410, G3411, G3415, G3510, G3515, G4410, G4411, G4510, G4511)'
arch=('i686' 'x86_64')
url='https://th.canon/en/support/PIXMA%20G3010/model'
license=('GPL-2.0-only' 'LicenseRef-Canon-IJ-Printer-Driver')
# CUPS uses Ghostscript via gstoraster to feed PDF jobs to rastertocanonij.
depends=('cups' 'ghostscript' 'glibc' 'libcups' 'libgcc' 'libstdc++' 'libusb' 'libxml2')
provides=("cnijfilter2=$pkgver")
conflicts=('cnijfilter2' 'cnijfilter2-g3010-bin')

_srcdir="cnijfilter2-source-$pkgver-1"
# https://th.canon/en/support/0100949001
source=("https://gdlp01.c-wss.com/gds/0/0100009490/01/$_srcdir.tar.gz"
        'driver.mk'
        'rastertocanonij.c'
        'compat.patch'
        'page-accounting.patch'
        'raster-tempfiles.patch'
        'filter-io.patch'
        'direct-ip.patch'
        'cnijbe2.7')
sha256sums=('187f986299ca9945397c72d30b735c216d115d91144502b937fe2850aa7cad40'
            '772e721a8adfe41937c3a93da8536fa1218c0f78f3dfb0ce93545d6a8bcd1a0e'
            'ff91f90d2b3959b85c368a59c1b16d5307f1b474742561f17e00c148e9285ddb'
            '9f98d54022e6ea6cf8507d7f064e6b46343c7f0bdec5bbd15cb68e3cfd97afc5'
            'ae399aace9944287d7d1121b16b462833a58b4bf34834a6e5eeb45dcf6ef012b'
            '3c5fe862f724f95eb0e6afa33a271f701662009f980c56cf7eb4fe93d426c2df'
            '31158b3177fb1c28ca35fef9eb3cf54279b40e8362f813178d4058acdac0be6b'
            'cbe0e38a888206ab42ca9ccb9794e1496064119856fe2989cd33caec583a51f8'
            '07bfd697eb5e973bce158e64a488796352b97f12f37cabd770a9631949494722')

# Canon supplies only binaries for the four protocol libraries.
if [[ $CARCH == x86_64 ]]; then
  _libdir=com/libs_bin64
elif [[ $CARCH == i686 ]]; then
  _libdir=com/libs_bin32
fi

prepare() {
  cd "$_srcdir" || return 1

  # Normalize Canon's CRLF file before applying the GCC and buffer fixes.
  sed -i 's/\r$//' lgmon3/src/cnijlgmon3.c
  patch -Np1 -i "$srcdir/compat.patch"
  patch -Np1 -i "$srcdir/page-accounting.patch"
  patch -Np1 -i "$srcdir/raster-tempfiles.patch"
  patch -Np1 -i "$srcdir/filter-io.patch"
  patch -Np1 -i "$srcdir/direct-ip.patch"
}

build() {
  cd "$_srcdir" || return 1
  make -f ../driver.mk CANON_LIBDIR="$_libdir"

  local po
  for po in lgmon3/po/*.po; do
    msgfmt "$po" -o "build/$(basename "$po" .po).mo"
  done
}

check() {
  cd "$_srcdir" || return 1
  # CUPS checks for root-owned filters. Test the new files, even on a first install.
  install -Dm755 -t build/test/usr/lib/cups/filter build/{cmdtocanonij2,cmdtocanonij3,rastertocanonij}
  fakeroot cupstestppd -q -R "$PWD/build/test" ppd/*.ppd

  # Validate direct IPv4, Canon MAC and USB URIs without contacting a printer.
  cc $CPPFLAGS $CFLAGS -std=gnu17 $LDFLAGS -Ilgmon3/src -o build/test/uri \
    lgmon3/src/cnijuri.c lgmon3/tests/uri.c
  build/test/uri
  build/cnijbe2 --help >build/test/help.txt
  grep -Fq 'cnijbe2://192.0.2.10/' build/test/help.txt

  # Exercise the newly built filters without a CUPS queue or printer.
  local -x LD_LIBRARY_PATH="$PWD/$_libdir" PPD="$PWD/ppd/canong3010.ppd"
  gs -q -dBATCH -dNOPAUSE -sDEVICE=cups -dcupsColorSpace=1 -dcupsBitsPerColor=8 \
    -g32x32 -sOutputFile=build/test/pages.ras -c 'showpage showpage'
  # Streamed copies are already expanded. Only replay input supplied by filename.
  build/rastertocanonij 1 test test 2 'media=A4' <build/test/pages.ras \
    >/dev/null 2>build/test/raster.log
  diff -u <(printf 'PAGE: 1 1\nPAGE: 2 1\n') <(grep '^PAGE:' build/test/raster.log)
  build/rastertocanonij 1 test test 2 '' build/test/pages.ras \
    </dev/null >/dev/null 2>build/test/file.log
  diff -u <(printf 'PAGE: %s 1\n' 1 2 3 4) <(grep '^PAGE:' build/test/file.log)
  if grep -F 'unrecognized option' build/test/{file,raster}.log; then return 1; fi

  # Neither a failed raster conversion nor an output error may report success.
  if build/rastertocanonij 1 test test 1 'media=A4' </dev/null \
      >/dev/null 2>build/test/input-error.log; then return 1; fi
  if build/rastertocanonij 1 test test 1 'media=A4' <build/test/pages.ras \
      >/dev/full 2>build/test/output-error.log; then return 1; fi
  if grep '^PAGE:' build/test/{input,output}-error.log; then return 1; fi

  # Exercise both temporary raster paths with more pages than open file slots.
  gs -q -dBATCH -dNOPAUSE -sDEVICE=cups -dcupsColorSpace=1 -dcupsBitsPerColor=8 \
    -g32x32 -sOutputFile=build/test/long.ras -c '60 {showpage} repeat' 2>build/test/gs.log
  (ulimit -Sn 24 && build/tocnpwg --duplexprint duplexnotumble \
    <build/test/long.ras >build/test/long.pwg)
  [[ $(grep -ao 'RaS2' build/test/long.pwg | wc -l) == 60 ]] || return 1

  local filter
  for filter in cmdtocanonij3 cmdtocanonij2; do
    [[ $filter == cmdtocanonij2 ]] && PPD="$PWD/ppd/canong3000.ppd"
    "build/$filter" 1 test test 1 '' "$filter/utilfiles/nozzlecheck.utl" \
      >/dev/null 2>build/test/nozzle.log
    diff -u <(echo 'PAGE: 1 1') <(grep '^PAGE:' build/test/nozzle.log)
    "build/$filter" 1 test test 1 '' "$filter/utilfiles/cleaning.utl" \
      >/dev/null 2>build/test/cleaning.log
    if grep -q '^PAGE:' build/test/cleaning.log; then return 1; fi
  done
}

package() {
  cd "$_srcdir" || return 1

  install -Dm755 -t "$pkgdir/usr/bin" build/{cnijlgmon3,tocanonij,tocnpwg}
  install -Dm755 -t "$pkgdir/usr/lib/cups/backend" build/cnijbe2
  install -Dm755 -t "$pkgdir/usr/lib/cups/filter" build/{cmdtocanonij2,cmdtocanonij3,rastertocanonij}
  install -Dm644 -t "$pkgdir/usr/lib" "$_libdir"/*.so.*
  install -Dm644 -t "$pkgdir/usr/lib/bjlib2" com/ini/cnnet.ini

  local filter mo lang
  for filter in cmdtocanonij2 cmdtocanonij3; do
    install -Dm644 -t "$pkgdir/usr/share/$filter" "$filter"/utilfiles/*.utl
  done
  install -Dm644 -t "$pkgdir/usr/share/cnijlgmon3" lgmon3/keytext/*.res
  for mo in build/*.mo; do
    lang=$(basename "$mo" .mo)
    install -Dm644 "$mo" "$pkgdir/usr/share/locale/$lang/LC_MESSAGES/cnijlgmon3.mo"
  done

  install -Dm644 -t "$pkgdir/usr/share/ppd" ppd/*.ppd
  install -Dm644 -t "$pkgdir/usr/share/doc/cnijfilter2" lproptions/*.txt
  install -Dm644 "$srcdir/cnijbe2.7" "$pkgdir/usr/share/man/man7/cnijbe2.7"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" doc/LICENSE*.txt
}
