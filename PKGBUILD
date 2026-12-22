# Maintainer: Goldbro233 <bowensun_06@outlook.com>
# SPDX-License-Identifier: 0BSD

pkgname=hillstone-scc-cli-bin
_appname=hillstone-scc-cli
# <Hillstone client version>_<CLI version>; a release of either one bumps pkgver.
pkgver=5.7.1.12488_0.1.4
pkgrel=1
_core_ver=${pkgver%_*}
_cli_ver=${pkgver#*_}
_upstream_url='https://images.hillstonenet.com/uploads/20260130/202601301535170117/o_HillstoneSecureConnect_5.7.1.12488_ff64cf12.run'
pkgdesc='Headless Hillstone Secure Connect VPN core service (GUI stripped) with IPC CLI (prebuilt binary)'
arch=('x86_64')
url='https://github.com/GoldBro233/hillstone-scc-cli'
license=('MIT' 'LicenseRef-Hillstone-Proprietary')
depends=('glibc' 'libgcc')
optdepends=(
    'gnome-keyring: Secret Service backend for user credentials'
    'kwallet: alternative Secret Service backend for user credentials'
)
makedepends=('7zip' 'python')
provides=("$_appname")
conflicts=("$_appname")
options=('!strip' '!debug')
install=hillstone-scc-cli-bin.install
source=(
    'extract-hillstone-core.py'
    'hillstone-scc.service'
)
source_x86_64=(
    "$_appname-$_cli_ver-x86_64.tar.gz::$url/releases/download/v$_cli_ver/$_appname-x86_64-unknown-linux-gnu.tar.gz"
    "HillstoneSecureConnect-$_core_ver.run::$_upstream_url"
)
noextract=("HillstoneSecureConnect-$_core_ver.run")
sha256sums=('4958415fde9e937c3080c2260e6fb922612e88992e07232559801586fcd3b10e'
            '6618fdab42f77e44c3c7807e6bc51e3abbad5fa183d197ac64880b56b5422de9')
sha256sums_x86_64=('713885427f141c950bb03eb4707b71ec81f682ef6bc08305c8040f124b48f285'
                   '08211634f204fed9ba94c033ad5a1334dc51773cbd4d52cf66d07cde7cbce0dc')

prepare() {
    python3 "$srcdir/extract-hillstone-core.py" \
        "$srcdir/HillstoneSecureConnect-$_core_ver.run" \
        "$srcdir/hillstone-core"

    test -f "$srcdir/hillstone-core/bin/HillstoneSecureConnectService"
    test ! -e "$srcdir/hillstone-core/bin/HillstoneSecureConnect"
}

package() {
    install -Dm755 "$srcdir/hillstone-scc-cli" "$pkgdir/usr/bin/hillstone-scc-cli"
    install -Dm755 "$srcdir/hillstone-core/bin/HillstoneSecureConnectService" \
        "$pkgdir/usr/lib/$_appname/HillstoneSecureConnectService"

    # The CLI and the systemd unit look these up under the unsuffixed name.
    install -dm755 "$pkgdir/usr/share/$_appname/resources"
    cp -a "$srcdir/hillstone-core/resources/." "$pkgdir/usr/share/$_appname/resources/"
    find "$pkgdir/usr/share/$_appname/resources" -type d -exec chmod 755 {} +
    find "$pkgdir/usr/share/$_appname/resources" -type f -exec chmod 644 {} +

    install -Dm644 "$srcdir/hillstone-scc.service" \
        "$pkgdir/usr/lib/systemd/system/hillstone-scc.service"
    # .install messages reference this path.
    install -Dm644 "$srcdir/config.example.toml" \
        "$pkgdir/usr/share/doc/$_appname/config.example.toml"
    install -Dm644 "$srcdir/README.md" \
        "$pkgdir/usr/share/doc/$_appname/README.md"
    install -Dm644 "$srcdir/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/hillstone-core/LICENSE-Hillstone" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE-Hillstone"
}
