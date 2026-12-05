pkgname=discord-phoenix
pkgver=2.0.2
pkgrel=1
pkgdesc="Discord Phoenix (development channel) desktop client with the account access gate patched"
arch=('x86_64')
url="https://github.com/Vendicated/DiscordPhoenixPatcher"
license=('custom')
depends=('gtk3' 'libnotify' 'libxss' 'nss' 'xdg-utils' 'libxtst' 'at-spi2-core' 'libpulse')
makedepends=('git' 'nodejs' 'brotli')
source=("git+https://github.com/Vendicated/DiscordPhoenixPatcher.git"
        "https://development.dl2.discordapp.net/distro/phoenix/development/linux/x64/$pkgver/full.distro")
sha256sums=('SKIP'
            '5689e6479bdccb547030349b3475df98b37b9874ed751b6d927ea683888ff084')
options=('!strip' '!debug' '!lto')
COMPRESSZST=(zstd -c -T0 -6 -)

prepare() {
  rm -rf "$srcdir/app"
  mkdir -p "$srcdir/app"
  brotli -dc "$srcdir/full.distro" | bsdtar -xf - -C "$srcdir/app" --strip-components=1 'files/*'

  # rewrite the "2026-11-phoenix-app-access" gate function to return true
  node "$startdir/patch-host.mjs" "$srcdir/DiscordPhoenixPatcher" "$srcdir/app/bin/DiscordDevelopment"
}

package() {
  install -dm755 "$pkgdir/opt/discord-phoenix"
  cp -a "$srcdir/app"/{bin,lib} "$pkgdir/opt/discord-phoenix/"

  install -Dm644 "$srcdir/app/share/applications/com.discord.libdiscord.desktop" \
    "$pkgdir/usr/share/applications/com.discord.libdiscord.desktop"
  cp -a "$srcdir/app/share/icons" "$srcdir/app/share/doc" "$pkgdir/usr/share/"

  install -dm755 "$pkgdir/usr/bin"
  ln -s /opt/discord-phoenix/bin/DiscordDevelopment "$pkgdir/usr/bin/discord-phoenix"
}
