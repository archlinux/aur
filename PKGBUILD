pkgname=discord-phoenix
pkgver=2.0.101991
pkgrel=1
pkgdesc="Discord Phoenix (development channel) desktop client with the account access gate patched"
arch=('x86_64' 'aarch64')
url="https://github.com/Vendicated/DiscordPhoenixPatcher"
license=('custom')
depends=('gtk3' 'libnotify' 'libxss' 'nss' 'xdg-utils' 'libxtst' 'at-spi2-core' 'libpulse')
makedepends=('git' 'nodejs')
source=("git+https://github.com/Vendicated/DiscordPhoenixPatcher.git" "discord-phoenix.desktop")
sha256sums=('SKIP' '8be0fce0efb4bed7fe51d6b7f2508e9631347f7bf95d8a17103c0b07c5ad3e7e')
# versioned filename: makepkg reuses an existing $SRCDEST file by name, so a
# plain full.distro would fail checksums after an update
source_x86_64=("full.distro-$pkgver::https://development.dl2.discordapp.net/distro/phoenix/development/linux/x64/$pkgver/full.distro")
sha256sums_x86_64=('9f61eb27b665b2cdb22d77c286f62041c1a603a37b678565e51e9d8d95f1e141')
# arm64 lags x64 upstream, so its version is tracked separately
_arm64ver=2.0.2
source_aarch64=("full.distro-$_arm64ver::https://development.dl2.discordapp.net/distro/phoenix/development/linux/arm64/$_arm64ver/full.distro")
sha256sums_aarch64=('86d0af33f9defaaae2e30450b5edc7518e26c1c74f3fedf28d051ff59846c403')
options=('!strip' '!debug' '!lto')
COMPRESSZST=(zstd -c -T0 -6 -)

prepare() {
  case "$CARCH" in
    x86_64) local arch=x64 distro=full.distro-$pkgver ;;
    aarch64) local arch=arm64 distro=full.distro-$_arm64ver ;;
  esac

  # .ts needs node >= 22.6: a PATH node (nvm) can be older than the repo one
  local nodever
  nodever=$(/usr/bin/node -p 'process.versions.node.split(".")[0]')
  if (( nodever < 22 )); then
    error "/usr/bin/node is v$nodever, patchDesktop.ts needs >= 22.6"
    return 1
  fi

  rm -rf "$srcdir/app"
  # patchDesktop enables experiments by default; --no-experiments would drop them
  /usr/bin/node "$srcdir/DiscordPhoenixPatcher/scripts/patchDesktop.ts" \
    --input "$srcdir/$distro" \
    --platform linux \
    --architecture "$arch" \
    --output "$srcdir/app"
}

package() {
  install -dm755 "$pkgdir/opt/discord-phoenix"
  cp -a "$srcdir/app"/{bin,lib} "$pkgdir/opt/discord-phoenix/"

  # 2.0.101081+ ships bin/discord-phoenix plus a launcher and packaging metadata, 2.0.2 does not
  if [[ -f $srcdir/app/DiscordDevelopment ]]; then
    cp -a "$srcdir/app/DiscordDevelopment" "$srcdir/app/discord-packaging.json" \
      "$pkgdir/opt/discord-phoenix/"
    # the launcher only execs bin/discord-phoenix relative to its own dir, and it
    # breaks when reached via a symlink in /usr/bin, so point at the binary
    local exe=bin/discord-phoenix
  else
    local exe=bin/DiscordDevelopment
  fi

  # 2.0.101081+ no longer ships a desktop entry or icons
  install -dm755 "$pkgdir/usr/share"
  cp -a "$srcdir/app/share/doc" "$pkgdir/usr/share/"
  [[ -d $srcdir/app/share/icons ]] && cp -a "$srcdir/app/share/icons" "$pkgdir/usr/share/"
  install -Dm644 "$srcdir/discord-phoenix.desktop" \
    "$pkgdir/usr/share/applications/discord-phoenix.desktop"

  install -dm755 "$pkgdir/usr/bin"
  ln -s "/opt/discord-phoenix/$exe" "$pkgdir/usr/bin/discord-phoenix"
}
