# Maintainer: Oleksandr Hrynchuk from Ukraine

pkgname=cnijfilter2-g3010-bin
pkgver=5.60
pkgrel=1
pkgdesc='Canon PIXMA G3010/G4010 printer driver, prebuilt (G3410, G3411, G3415, G3510, G3515, G4410, G4411, G4510, G4511)'
arch=('i686' 'x86_64')
url='https://th.canon/en/support/PIXMA%20G3010/model'
license=('GPL-2.0-only' 'LicenseRef-Canon-IJ-Printer-Driver')
# CUPS uses Ghostscript via gstoraster to feed PDF jobs to rastertocanonij.
depends=('cups' 'ghostscript' 'glibc' 'libcups' 'libgcc' 'libstdc++' 'libusb' 'libxml2-legacy')
provides=("cnijfilter2=$pkgver" "cnijfilter2-g3010=$pkgver")
conflicts=('cnijfilter2' 'cnijfilter2-g3010')
options=('!strip')

# Canon's Debian release is independent of pkgrel.
_debver="$pkgver-1"
# https://th.canon/en/support/0100948801
source=("https://gdlp01.c-wss.com/gds/8/0100009488/01/cnijfilter2-${_debver}-deb.tar.gz")
sha256sums=('d75344561828eb180f34d6fd2d5b1a05eb03aca31365896589b7fcbcb75ab985')

package() {
  local debarch
  if [[ $CARCH == x86_64 ]]; then
    debarch=amd64
  elif [[ $CARCH == i686 ]]; then
    debarch=i386
  else
    return 1
  fi

  local deb="cnijfilter2-${_debver}-deb/packages/cnijfilter2_${_debver}_${debarch}.deb"
  bsdtar -xOf "$deb" data.tar.gz | bsdtar -xf - --no-same-owner -C "$pkgdir" ./usr

  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/cnijfilter2"/LICENSE* "$pkgdir/usr/share/licenses/$pkgname/"
}
