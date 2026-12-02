# Maintainer: Mikołaj <mikolaj.q@wp.pl>

pkgname=profak-bin
pkgver=1.21.1
pkgrel=1
pkgdesc="Simple, free Polish invoicing program: invoices, KSeF, JPK, PIT and ZUS (precompiled binary)"
arch=('x86_64')
url="https://github.com/lkosson/profak"
license=('LicenseRef-ProFak')
# Self-contained .NET build: runtime bundled; ICU (pl-PL culture) and OpenSSL
# (KSeF, GUS, VAT whitelist, e-mail) are loaded at run time, as are the X11
# libraries used by Avalonia.
depends=('glibc' 'libgcc' 'libstdc++' 'zlib' 'fontconfig' 'icu' 'openssl'
         'libx11' 'libxcursor' 'libxext' 'libxi' 'libxrandr' 'libice' 'libsm'
         'hicolor-icon-theme')
makedepends=('icoutils')
optdepends=('gtk3: native file chooser dialogs'
            'libglvnd: hardware-accelerated rendering'
            'lttng-ust2.12: CoreCLR tracing')
provides=('profak')
conflicts=('profak')
options=('!strip' '!debug')
source=("ProFak-$pkgver-linux.tar.gz::$url/releases/download/v$pkgver/ProFak-$pkgver-linux.tar.gz"
        "profak-$pkgver.ico::https://raw.githubusercontent.com/lkosson/profak/v$pkgver/ikona.ico"
        "profak-$pkgver-README.md::https://raw.githubusercontent.com/lkosson/profak/v$pkgver/README.md"
        'profak.sh'
        'profak.desktop')
sha256sums=('ad52b46c0224408fd42689e73b2f6c6444ef971ce69bcd3df7ac1e78904077ab'
            'bf18eaaf89c1a53e3380d0705cd47ab1d53c6570a1b87ff4f1dafeda331ee630'
            '2fdb122cadee63070b59238ffb76b52f65b9b0053befab9d02ec204c54b6c701'
            'ea303e1759742ab89c9e212528e5c61ee28babc4196bec29976a5cd9dd43073b'
            '62bbdc4e14c9736c210cb53f866de8fade6c893d622eb080496314c94933d214')

prepare() {
  rm -rf ikony
  mkdir ikony
  icotool -x -o ikony "profak-$pkgver.ico"
  # The licence is the "Licencja" section of the README.
  sed -n '/^## Licencja/,$p' "profak-$pkgver-README.md" > LICENSE
  [[ -s LICENSE ]]
}

package() {
  # Read-only install: on first start ProFak cannot write its marker next to
  # the binary, so it offers a per-user database in ~/.local/share/ProFak.
  install -d "$pkgdir/usr/lib/profak"
  cp -dr --no-preserve=ownership ProFak/bin/. "$pkgdir/usr/lib/profak/"
  find "$pkgdir/usr/lib/profak" -type d -exec chmod 0755 {} +
  find "$pkgdir/usr/lib/profak" -type f -exec chmod 0644 {} +
  chmod 0755 "$pkgdir/usr/lib/profak/ProFak" "$pkgdir/usr/lib/profak/createdump"

  install -Dm0755 profak.sh "$pkgdir/usr/bin/profak"
  install -Dm0644 -t "$pkgdir/usr/share/applications/" profak.desktop
  local png size
  for png in ikony/*.png; do
    size=${png##*_}       # profak-X.Y.Z_1_32x32x24.png -> 32x32x24.png
    size=${size%%x*}
    install -Dm0644 "$png" "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/profak.png"
  done
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
