# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=elecwhat
pkgver=1.16.2
pkgrel=1
pkgdesc='Simple desktop WhatsApp client for Linux'
arch=('x86_64')
url='https://github.com/piec/elecwhat'
license=('GPL-3.0-only')
depends=('electron' 'hicolor-icon-theme' 'libstdc++')
makedepends=('nodejs' 'npm')
conflicts=('elecwhat-bin')
options=('!debug')
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/piec/elecwhat/archive/refs/tags/v$pkgver.tar.gz"
    # GitHub source archives only contain Git LFS pointer files for the images
    "app-512.png::https://github.com/piec/elecwhat/raw/v$pkgver/static/app-512.png"
    "app.png::https://github.com/piec/elecwhat/raw/v$pkgver/static/app.png"
    "$pkgname"
)
sha256sums=(
    '08e08af0f800f49ea45af436c234e9e4b58fdade3d8df9d798b275e7a04ba4cf'
    '72e93aafe32142ca912effb4aafb5609fd5d1a16c02c3c5c1db03b386f9fc8cd'
    'f072239f7e5b3a3dd13ca8d7438b55a98971455dec7107e2b3abce7d23a5255d'
    'a06f6f4fe6213483d7f1971455b1ff4ba7d6e8d26c4e10dc9e22b3a4592789fd'
)

prepare() {
    cd "$srcdir/$pkgname-$pkgver"
    cp "$srcdir/app-512.png" static/app-512.png
    cp "$srcdir/app.png" static/app.png
}

build() {
    cd "$srcdir/$pkgname-$pkgver"

    # Install production dependencies only. The root postinstall wants dev-only
    # patch-package/electron-builder; sharp works from its prebuilt optional
    # packages, so no install scripts are needed.
    npm ci --omit=dev --ignore-scripts --no-audit --no-fund --cache "$srcdir/npm-cache"
}

package() {
    cd "$srcdir/$pkgname-$pkgver"

    install -d "$pkgdir/usr/lib/$pkgname"
    cp -a package.json LICENSE src src-web static locales node_modules "$pkgdir/usr/lib/$pkgname/"

    # sharp ships both glibc and musl builds; Arch is glibc-only
    rm -rf "$pkgdir/usr/lib/$pkgname/node_modules/@img/"*musl*

    # Drop unused CLI entry points (they would otherwise imply a runtime
    # dependency on the system nodejs)
    find "$pkgdir/usr/lib/$pkgname/node_modules" -type d \( -name bin -o -name .bin \) -prune -exec rm -rf {} +

    install -Dm755 "$srcdir/$pkgname" "$pkgdir/usr/bin/$pkgname"

    install -Dm644 static/app-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Keep the desktop entry in sync with upstream's electron-builder config
    install -d "$pkgdir/usr/share/applications"
    node --input-type=module -e '
        import { desktopEntry } from "./src/desktop-entry.mjs";
        process.stdout.write(desktopEntry({ exec: "elecwhat %U", icon: "elecwhat" }));
    ' > "$pkgdir/usr/share/applications/$pkgname.desktop"
    chmod 644 "$pkgdir/usr/share/applications/$pkgname.desktop"
}
