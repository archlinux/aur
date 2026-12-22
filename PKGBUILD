# Maintainer: AlphaLynx <alphalynx at alphalynx dot dev>
# Contributor: Mark Wagie <mark dot wagie at proton dot me>

pkgname=proton-mail-git
_name=${pkgname%-git}
pkgver=1.16.1.r72257.g7ea19be
pkgrel=1
pkgdesc='Proton official desktop application for Proton Mail and Proton Calendar'
arch=(any)
url=https://proton.me/mail
license=(GPL-3.0-or-later)
_electron=electron43
depends=(bash $_electron hicolor-icon-theme)
makedepends=(git jq 'nodejs>=26.15.1' pnpm)
provides=($_name)
conflicts=($_name)
source=(ProtonWebClients::git+https://github.com/ProtonMail/WebClients.git
        proton-mail.desktop
        proton-mail.sh)
b2sums=('SKIP'
        'f0a2b4eca51362b204f487c6484e07080b2d953f38acb3b7ce81a05394fe2f57e5fd42f8806111c467aa528e539654a6b1adc3965328668c4734b3eecf3407e9'
        '45d089576f2260cc425b6c9bdde79e882b24c7dd4b8173f485fb67a0d0ccaf451dbba6f403f3bd8a0d622d99132d076da79984525ed8f89e97738557e8e23bad')

pkgver() {
    cd ProtonWebClients
    printf "%s.r%s.g%s" \
        "$(jq -r '.version' applications/inbox-desktop/package.json)" \
        "$(git rev-list --count HEAD)" \
        "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd ProtonWebClients

    # Find out which major release of electron this version of proton-mail requires
    local _electron_major=$(pnpm list --lockfile-only --filter proton-inbox-desktop electron --json | jq -r '.[0].devDependencies.electron.version | split(".")[0]')

    # Check if we depend on the correct electron version
    if [ "$_electron" != "electron$_electron_major" ] ; then
        echo "Error: Incorrect electron version detected. Please change the value of \"_electron\" from \"$_electron\" to \"electron$_electron_major\"."
        return 1
    fi

    # Specify electron version in launcher
    sed -i "s|@ELECTRON@|$_electron|" "$srcdir/proton-mail.sh"

    sed -i '/"preinstall":/d' package.json

    pnpm install --frozen-lockfile --filter 'proton-inbox-desktop...' --ignore-scripts \
        --trust-lockfile \
        --config.@protontech:registry=https://registry.npmjs.org/ \
        --config.@proton-meet:registry=https://registry.npmjs.org/ \
        --store-dir "$srcdir/.pnpm-store"
}

build() {
    cd ProtonWebClients
    pnpm --filter proton-inbox-desktop run package
}

check() {
    cd ProtonWebClients
    pnpm --filter proton-inbox-desktop run test
}

package() {
    install -Dm755 $_name.sh "$pkgdir/usr/bin/$_name"
    install -Dm644 $_name.desktop -t "$pkgdir/usr/share/applications"

    cd ProtonWebClients/applications/inbox-desktop
    install -d "$pkgdir/usr/share/$_name"
    cp out/"Proton Mail"-linux-*/resources/* "$pkgdir/usr/share/$_name/"

    cd assets
    install -Dm644 icons/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_name.png"
    install -Dm644 icons/icon@2x.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/$_name.png"
    install -Dm644 linux/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_name.svg"
}
