# Maintainer: AlphaLynx <alphalynx at alphalynx dot dev>

pkgname=proton-pass-git
_name=${pkgname%-git}
pkgver=1.46.0.r72257.g7ea19be
pkgrel=1
pkgdesc='Proton official password manager'
arch=(x86_64)
url=https://proton.me/pass
license=(GPL-3.0-or-later)
_electron=electron44
depends=(bash $_electron glibc hicolor-icon-theme libgcc libxkbcommon)
makedepends=(git jq nodejs pnpm rustup)
provides=($_name)
conflicts=($_name)
source=(ProtonWebClients::git+https://github.com/ProtonMail/WebClients.git
        proton-pass.desktop
        proton-pass.sh)
b2sums=('SKIP'
        '8c98df9532c76667ee88211be72b14b233f9fb84e921bfb045ae6f9d74dc314489a9917452246018c1923e9d99fb5e195cf137f656e1f1d17bd8d22f9369c054'
        '9d30272588cb239c81c8cf91385cbde044701cb8eccb884be2e51b3248a15a93f10e2eccdde732c041564a80a1feb8a23c91a90ea9651a3dd448e5540d4e2570')

pkgver() {
    cd ProtonWebClients
    printf "%s.r%s.g%s" \
        "$(jq -r '.version' applications/pass-desktop/package.json)" \
        "$(git rev-list --count HEAD)" \
        "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd ProtonWebClients

    # Find out which major release of electron this version of proton-pass requires
    local _electron_major=$(pnpm list --lockfile-only --filter proton-pass-desktop electron --json | jq -r '.[0].devDependencies.electron.version | split(".")[0]')

    # Check if we depend on the correct electron version
    if [ "$_electron" != "electron$_electron_major" ] ; then
        echo "Error: Incorrect electron version detected. Please change the value of \"_electron\" from \"$_electron\" to \"electron$_electron_major\"."
        return 1
    fi

    # Specify electron version in launcher
    sed -i "s|@ELECTRON@|$_electron|" "$srcdir/proton-pass.sh"

    # Fix tray icon path to use app directory
    sed -i "s/app.isPackaged ? process.resourcesPath : app.getAppPath()/require('path').dirname(app.getAppPath())/" \
        applications/pass-desktop/src/main.ts

    sed -i '/"preinstall":/d' package.json
    sed -i '/^@protontech:registry=/d' .npmrc

    export SENTRYCLI_SKIP_DOWNLOAD=1
    pnpm install --frozen-lockfile --trust-lockfile --store-dir "$srcdir/.pnpm-store" \
        --filter proton-pass-desktop... --filter @proton-pass-desktop/native
}

build() {
    cd ProtonWebClients
    export RUSTUP_TOOLCHAIN=stable
    pnpm --filter proton-pass-desktop run build:desktop
}

check() {
    cd ProtonWebClients
    pnpm --filter proton-pass-desktop run test:ci
}

package() {
    install -Dm755 $_name.sh "$pkgdir/usr/bin/$_name"
    install -Dm644 $_name.desktop "$pkgdir/usr/share/applications/$_name.desktop"

    cd "ProtonWebClients/applications/pass-desktop/out/Proton Pass-linux-x64"
    install -d "$pkgdir/usr/lib/$_name"
    cp -r resources "$pkgdir/usr/lib/$_name/"

    install -Dm644 resources/assets/logo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_name.svg"
    install -Dm644 resources/assets/logo.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_name.png"
}
