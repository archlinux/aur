# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=EasyExtractUnitypackage
pkgname=easyextractunitypackage-bin
pkgver=2.10.11
pkgrel=1
pkgdesc="Powerful tool to extract, inspect, and manage Unity packages (.unitypackage) without opening Unity Editor"
arch=('x86_64')
url="https://github.com/HakuSystems/EasyExtractUnitypackage"
license=('LicenseRef-proprietary')
depends=('libgcc' 'libstdc++' 'zlib' 'fontconfig')
provides=("easyextractunitypackage=$pkgver")
conflicts=('easyextractunitypackage')
source=("$pkgname-$pkgver.nupkg::https://github.com/HakuSystems/$_pkgname/releases/download/V$pkgver/EasyExtractCrossPlatform-$pkgver-linux-full.nupkg"
        "easyextract.png::https://raw.githubusercontent.com/HakuSystems/$_pkgname/main/EasyExtractUnitypackageRework/EasyExtractCrossPlatform/Assets/AppLogo.png")
sha256sums=('e5fcf171742c9fc070fd887724f4df4783eb3590bf616c73a88c395407f062c1'
            '53efada8b952471ce2634f7e705abf99cfa802f744c13b02f2985afab35291c0')
options=('!debug' '!strip')

package() {
  install -Dm755 lib/app/EasyExtractCrossPlatform.AppImage "$pkgdir/usr/bin/easyextractunitypackage"

  # Icon
  install -Dm644 easyextract.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/easyextract.png"

  # Desktop entry
  install -Dm644 /dev/null "$pkgdir/usr/share/applications/easyextract-unitypackage.desktop"
  cat > "$pkgdir/usr/share/applications/easyextract-unitypackage.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Extract with EasyExtract
Comment=Extract Unity packages without Unity Editor
Exec=easyextractunitypackage --extract %F
Icon=easyextract
Categories=Utility;Archiving;
MimeType=application/x-unitypackage;
Terminal=false
NoDisplay=false
EOF
}
