# Maintainer: umceko <umutcevdetkocak@gmail.com>

_pkgname=hearth
pkgname=hearth-git
pkgver=1.0.0.r67.g6093291
pkgrel=1
pkgdesc="Custom Discord desktop app with Vencord preinstalled, forked from Vesktop"
arch=('x86_64' 'aarch64')
url="https://github.com/hearthdesktop/hearth"
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'gtk3' 'libglvnd' 'libnotify' 'libxss' 'libxtst' 'nss' 'xdg-utils')
makedepends=('git' 'nodejs' 'pnpm' 'python')
optdepends=('obs-vkcapture: share games through game capture'
            'pipewire: screenshare audio')
provides=('hearth')
conflicts=('hearth')
options=('!strip' '!debug')
source=("${_pkgname}::git+${url}.git"
        "hearth.desktop")
sha256sums=('SKIP'
            '17e95985e0f8cc79dc5015bb33d8782623039565fb58c89d938d92a5ada1853f')

pkgver() {
    cd "$_pkgname"
    git describe --long --tags --abbrev=7 --match 'v[0-9]*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "$_pkgname"
    export npm_config_manage_package_manager_versions=false
    pnpm install --frozen-lockfile
    pnpm -C packages/libhearth install --frozen-lockfile
    pnpm -C packages/libhearth run build
    pnpm -C packages/vkcapture install --frozen-lockfile
    pnpm -C packages/vkcapture run build
    pnpm package:dir
}

package() {
    cd "$_pkgname"

    install -d "$pkgdir/opt/Hearth" "$pkgdir/usr/bin"
    cp -a dist/linux-*unpacked/. "$pkgdir/opt/Hearth/"
    ln -s /opt/Hearth/hearth "$pkgdir/usr/bin/hearth"

    install -Dm644 "$srcdir/hearth.desktop" "$pkgdir/usr/share/applications/hearth.desktop"
    install -Dm644 build/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/hearth.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
