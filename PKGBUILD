# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=bartizan
pkgver=0.11.15
pkgrel=1
pkgdesc='SSH terminals and remote browsing'
url='https://github.com/ryanpetris/bartizan'
arch=('x86_64')
license=('MIT')
_electron=electron44
depends=("$_electron" 'glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'openssh')
makedepends=('nodejs>=24' 'npm' 'python')
optdepends=('xdg-utils: open links in an external browser')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
b2sums=('a61392908ce2a537fe155ca6766a6704e4e250ff9ad6a02ee0fd84e0b0030b994a6862389e502aa5d225db90aaa980c83ad0cfad0599746cda36fa88ad5abedc')

prepare() {
    cd "$pkgname-$pkgver"
    # Upstream's postinstall downloads a separate copy of Electron.
    npm ci --ignore-scripts --no-audit --no-fund
}

build() {
    cd "$pkgname-$pkgver"
    npm_package_config_node_gyp_nodedir=/usr npm rebuild node-pty
    npm run build
    node_modules/.bin/electron-builder --linux --dir --publish never \
        --config.electronDist="/usr/lib/$_electron" --config.extraMetadata.version="$pkgver"
}

check() {
    cd "$pkgname-$pkgver"
    make check
    ELECTRON_RUN_AS_NODE=1 "/usr/lib/$_electron/electron" scripts/check-pty.cjs release/linux-unpacked/resources/app.asar "$pkgver"
}

package() {
    cd "$pkgname-$pkgver"
    install -d "$pkgdir/usr/lib/$pkgname"
    cp -r release/linux-unpacked/resources/app.asar{,.unpacked} "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<EOF
#!/bin/sh
exec /usr/bin/$_electron /usr/lib/$pkgname/app.asar "\$@"
EOF
    install -Dm644 "packaging/$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
    install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
