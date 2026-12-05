pkgname=discord-phoenix
pkgver=2.0.2
pkgrel=1
pkgdesc="Discord Phoenix (development channel) desktop client with the account access gate patched"
arch=('x86_64')
url="https://github.com/Vendicated/DiscordPhoenixPatcher"
license=('custom')
depends=('gtk3' 'libnotify' 'libxss' 'nss' 'xdg-utils' 'libxtst' 'at-spi2-core' 'libpulse')
makedepends=('git' 'nodejs' 'curl' 'jq')
source=("git+https://github.com/Vendicated/DiscordPhoenixPatcher.git")
sha256sums=('SKIP')
options=('!strip' '!debug' '!lto')
COMPRESSZST=(zstd -c -T0 -6 -)

pkgver() {
  curl -fsSL 'https://updates.discord.com/distributions/phoenix/manifests/latest?platform=linux&arch=x64&channel=development' |
    jq -r '.full.host_version | join(".")'
}

prepare() {
  # the patcher downloads Discord's official build, verifies its sha256 and rewrites the gate check
  rm -rf "$srcdir/app"
  cd "$srcdir/DiscordPhoenixPatcher"
  node scripts/patchDesktop.ts --platform linux --architecture x64 --output "$srcdir/app"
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
