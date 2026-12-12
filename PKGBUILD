# Maintainer: Alper Ortac <alportac@gmail.com>
# Adapted from the Infinitary Labs Arch package recipe.
pkgname=infinitary-bin
pkgver=0.8.18
pkgrel=1
pkgdesc="Your own AI studio: a first mate and crew that work for you"
arch=('x86_64' 'aarch64')
url="https://getinfinitary.com/"
license=('MIT')
# git: Linux ships no git of its own; the app's crew works through the system's.
# xorg-server-xvfb: running work for another computer, the app draws its
# hidden windows on a display of its own.
depends=('polkit' 'git' 'xorg-server-xvfb' 'gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'libnotify' 'libsecret' 'xdg-utils' 'at-spi2-core' 'util-linux-libs' 'mesa')
# Secrets keeps its keys in the session's secret store; pacman installs no
# optional dependency, so it lists GNOME Keyring first beside KWallet's and
# KeePassXC's (docs/linux-packages.md, "A secret store").
optdepends=('gnome-keyring: a secret store for Secrets'
            'kwallet: a secret store for Secrets'
            'keepassxc: a secret store for Secrets, with its Secret Service integration turned on')
# It takes the place of Firstmate 3000's packages, which provided
# firstmate-3000 (docs/linux-packages.md, "Arch, Omarchy and NixOS").
provides=('infinitary' 'firstmate-3000')
conflicts=('infinitary' 'firstmate-3000' 'infinitary-alpha-bin')
replaces=('firstmate-3000' 'firstmate-3000-bin')
options=('!strip' '!debug')
_base="https://downloads.getinfinitary.com/releases/v${pkgver}/infinitary-${pkgver}-linux"
source_x86_64=("${_base}-amd64.deb")
source_aarch64=("${_base}-arm64.deb")
noextract=("infinitary-${pkgver}-linux-amd64.deb" "infinitary-${pkgver}-linux-arm64.deb")
sha256sums_x86_64=('93189fc4cbda3e65a76cc8b585542e2c179472516ef18fd1f5c410731a0a8c3a')
sha256sums_aarch64=('854046a6c33066c268fca2814127387a946ada606842aeaa3d90063759df04d5')

package() {
  local debarch=amd64
  if [[ $CARCH == aarch64 ]]; then debarch=arm64; fi
  bsdtar -xOf "infinitary-${pkgver}-linux-${debarch}.deb" 'data.tar.*' | bsdtar -xf - -C "$pkgdir"
  # The Ubuntu package links its command and loads its sandbox profile in
  # its install script; Arch keeps Chromium's sandbox through the system's
  # user namespaces, so the helper stays an ordinary program.
  chmod 0755 "$pkgdir/opt/infinitary/chrome-sandbox"
  rm -f "$pkgdir/opt/infinitary/resources/apparmor-profile"
  install -d "$pkgdir/usr/bin"
  # The command is the Ubuntu package's launcher, which turns the sandbox off
  # only where it cannot start, as in a container (docs/linux-packages.md,
  # "The sandbox").
  ln -s /opt/infinitary/resources/launcher/infinitary "$pkgdir/usr/bin/infinitary"
  # The menu entry starts it too, as the Ubuntu package's install script
  # makes it.
  sed -i 's|^Exec=/opt/infinitary/infinitary |Exec=/opt/infinitary/resources/launcher/infinitary |' \
    "$pkgdir/usr/share/applications/infinitary.desktop"
  # Your own command by its short name, and its old name for one release
  # (docs/linux-packages.md, "Your own command").
  ln -s /opt/infinitary/resources/axi-bin/infinitary-axi "$pkgdir/usr/bin/infinitary-axi"
  ln -s /opt/infinitary/resources/axi-bin/infinitary-inbox-axi "$pkgdir/usr/bin/infinitary-inbox-axi"
  # Firstmate 3000's program path, as the Ubuntu package leaves it
  # (docs/linux-packages.md, "The old program path"): what an older app set
  # up to start at login or in the background still starts this one.
  install -d "$pkgdir/opt/firstmate-3000"
  ln -s /opt/infinitary/infinitary "$pkgdir/opt/firstmate-3000/firstmate-3000"
  ln -s /opt/infinitary/infinitary "$pkgdir/usr/bin/firstmate-3000"
  install -Dm644 "$pkgdir/opt/infinitary/LICENSE.electron.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  install -Dm644 "$pkgdir/opt/infinitary/resources/licenses/Infinitary-LICENSE.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/Infinitary-LICENSE.txt"
  # What the app's update notice reads (src/core/update/linuxInstall.ts): an
  # Arch package of its own channel, updated with makepkg and pacman.
  printf 'arch\n' > "$pkgdir/opt/infinitary/resources/package-type"
  printf '{"schemaVersion":1,"channel":"stable","version":"%s"}\n' "$pkgver" > "$pkgdir/opt/infinitary/resources/update-channel.json"
}
