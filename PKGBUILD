pkgname=waterball-git
pkgver=0.1.15.r2.35960e0
pkgrel=1
pkgdesc="Modern PTT/BBS client built with Tauri"
arch=('x86_64')
url="https://github.com/cerebellum92/waterball"
license=('MIT')
depends=('webkit2gtk-4.1' 'nodejs')
makedepends=('cargo' 'npm' 'git' 'appmenu-gtk-module' 'libappindicator-gtk3' 'librsvg' 'xdotool')
optdepends=('appmenu-gtk-module' 'libappindicator-gtk3')
source=("git+${url}.git"
        'update-cargo.diff')
sha256sums=('SKIP'
            'bf633b34d65cae5df3e255da62081598cf73587169a567c6ad96d87dc2d75bef')
options=('!debug' '!lto')

pkgver() {
    cd "waterball"
    git describe --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g;s/^v//'
}

prepare() {
    cd "waterball"
    mkdir -p dist
    patch -Np1 -i "$srcdir/update-cargo.diff"
    sed 's,users: 5000,users: 45000,' -i src/blacklist.js
}

build() {
    cd "waterball"
    npm ci
    npm run tauri build -- --no-bundle
}

package() {
    cd "waterball"
    install -Dm755 "src-tauri/target/release/bbsterm" "${pkgdir}/usr/bin/waterball"
    install -Dm644 "src-tauri/icons/32x32.png" "${pkgdir}/usr/share/icons/hicolor/32x32/apps/waterball.png"
    install -Dm644 "src-tauri/icons/128x128.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/waterball.png"
  install -Dm644 "src-tauri/icons/128x128@2x.png" "${pkgdir}/usr/share/icons/hicolor/128x128@2/apps/waterball.png"

    install -Dm644 /dev/stdin ${pkgdir}/usr/share/applications/waterball.desktop <<END
[Desktop Entry]
Type=Application
Name=Waterball
Comment=跨平台 BBS 連線軟體
Exec=/usr/bin/waterball
Icon=waterball
Terminal=false
Categories=Network;Chat;
StartupWMClass=Waterball
END
}
