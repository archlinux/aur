# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=discord-phoenix-sunbird-bin
pkgver=2026.11.30.1711_a501a6b
pkgrel=1
pkgdesc="Sunbird plugin runtime and access-gate loader for Discord Phoenix (prebuilt, preloaded by a launcher)"
arch=('x86_64')
url="https://sunbird.tools/"
license=('EUPL-1.2')
depends=('discord-phoenix-bin')
options=('!strip' '!debug')
# Sunbird's prebuilt x86_64 loader. Nothing in Discord is modified: the launcher
# preloads it with LD_PRELOAD, like Sunbird's own installer. The URL is unversioned,
# so the checksum changes whenever Sunbird publishes a new loader.
source=("libphoenix-${pkgver}.so::https://assets.sunbird.tools/plugins/libphoenix-linux-x86_64.so"
        "discord-phoenix-sunbird.sh"
        "discord-phoenix-sunbird.desktop"
        "discord-phoenix-sunbird-gate-only.desktop")
sha256sums=('aa447c87256fb289210ba90ea1c088aedda08de23e3f2191fc4194df74d60c54'
            'ee306304fa8b72b6890afa65e2713467257d6e50aa8691be20f67001b3a6e57c'
            '6c25d04f09615d31f8e12c159606a8cfd44a82fd0e630fe915d5a344e3982473'
            'aded54903d4eefce0a7e09830cf7ac5039f3d765f5b10e98c073efa125f4f4c1')

package() {
	install -Dm755 "$srcdir/libphoenix-${pkgver}.so" "$pkgdir/usr/lib/discord-phoenix-sunbird/libphoenix.so"
	install -Dm755 "$srcdir/discord-phoenix-sunbird.sh" "$pkgdir/usr/bin/discord-phoenix-sunbird"
	install -Dm644 "$srcdir/discord-phoenix-sunbird.desktop" "$pkgdir/usr/share/applications/discord-phoenix-sunbird.desktop"
	install -Dm644 "$srcdir/discord-phoenix-sunbird-gate-only.desktop" "$pkgdir/usr/share/applications/discord-phoenix-sunbird-gate-only.desktop"
}
