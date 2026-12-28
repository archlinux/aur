# Maintainer: kanya-approve

pkgname=lorex-cloud-client
pkgver=1.0.0.R.230608
pkgrel=1
_build=2025-2-12-8.15.55
pkgdesc="Lorex security camera and recorder client (uses Wine)"
arch=('x86_64')
url="https://www.lorex.com/blogs/help/lorex-mobile-apps-software-downloads"
license=('LicenseRef-Lorex')
depends=('hicolor-icon-theme' 'wine')
makedepends=('7zip' 'clang' 'imagemagick' 'lld')
options=('!strip')
_exe="General_LorexCloud-Win64_International_IS_V$pkgver-$_build.exe"
source=("https://cdn.lorex.com/downloads/apps_updates/Lorex-Cloud-Client/$_exe"
        "$pkgname.desktop"
        "$pkgname.sh"
        "joinleaf.c"
        "lorex-start.c")
sha256sums=('27102be1ac5365720c67aff60c80fe6bdf3db096dd9aba540d51ad1d57e74a78'
            '584a3a45285503d53c2f8104b0fbba6c7f4656d380dc84fafd71b06827b549f3'
            'a90fc1503c62426ba25ffc75ab8a3a9755dd12130c8ce34a7cd6f7ab092de31a'
            'd0fdb7b0bbcbae5bb9b73e8b37deaca377ba0a2b10f4af8944c3f12dc0ea7b43'
            '0a2d0cb6f6c3681bb2d7378bdf1a6eea55941d9440ff951ff81e4ad68f3faf19')

prepare() {
  7z x -y -bd -oapp "$_exe"
  find app/LorexCloud -type f \( -iname '*.exp' -o -iname '*.ilk' -o -iname '*.lib' -o -iname '*.pdb' \) -delete
  # Lorex's installer does this rename; without it, video never plays.
  mv app/LorexCloud/{Dahua,}Adaptor.dll
  7z x -y -bd -oicon app/LorexCloud/LorexCloud.exe .rsrc/2052/ICON/1.ico
  magick icon/.rsrc/2052/ICON/1.ico icon.png
}

build() {
  local cc=(clang --target=x86_64-w64-windows-gnu -O2 -Wall -fuse-ld=lld -nostdlib -nostdlibinc
            -isystem /usr/include/wine/msvcrt -isystem /usr/include/wine/windows
            -L/usr/lib/wine/x86_64-windows)
  "${cc[@]}" -shared -Wl,--entry,DllMain joinleaf.c -o joinleaf.dll -lkernel32 -lws2_32
  "${cc[@]}" -mwindows -Wl,--entry,start lorex-start.c -o lorex-start.exe -lkernel32
}

package() {
  install -d "$pkgdir/usr/share"
  cp -r app/LorexCloud "$pkgdir/usr/share/$pkgname"
  chmod -R u=rwX,go=rX "$pkgdir/usr/share/$pkgname"
  install -m644 joinleaf.dll lorex-start.exe -t "$pkgdir/usr/share/$pkgname"
  install -Dm644 'app/$PLUGINSDIR/licenseEN.rtf' "$pkgdir/usr/share/licenses/$pkgname/LICENSE.rtf"
  install -Dm644 icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
  install -Dm644 $pkgname.desktop -t "$pkgdir/usr/share/applications"
  install -Dm755 $pkgname.sh "$pkgdir/usr/bin/$pkgname"
}
