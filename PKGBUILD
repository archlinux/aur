# Maintainer: RAMA
# RPM-based packaging of the official xAI Grok Bot release.
# Upstream publishes a yum repo; check-update.sh reads it for new versions.
pkgname=grok-bot-desktop-bin
_pkgname=grok-bot
pkgver=1.10.0
pkgrel=1
pkgdesc='Grok Bot desktop agent from xAI (official RPM, app files unmodified)'
arch=('x86_64')
url='https://cursor.com'
license=('LicenseRef-Proprietary')
depends=(
  gtk3
  libnotify
  nss
  libxss
  libxtst
  xdg-utils
  at-spi2-core
  util-linux-libs
  libsecret
  hicolor-icon-theme
  alsa-lib
  libappindicator
  libxkbcommon
  libdrm
  mesa
)
optdepends=('apparmor: load the shipped userns profile')
provides=('sand')
conflicts=('grok-bot' 'grok-bot-bin' 'grok-bot-cursor' 'sand' 'grokbot-linux-port' 'grokbot-linux-port-bin')
options=('!strip' '!debug')
install=grok-bot.install
source=(
  "https://downloads.cursor.com/yumrepo/grok-bot/${_pkgname}-${pkgver}-1.${CARCH}.rpm"
  'grok-bot.sh'
)
noextract=("${_pkgname}-${pkgver}-1.${CARCH}.rpm")
sha256sums=(
  '9803ca9ee945af91420bd1a2926c108413cf5776df54754aaf19ca115d24669b'
  '6da60599ec9f6a058637661d2363156edec72af41e0ff884207cdaacbf686895'
)

package() {
  # bsdtar (libarchive) reads RPM payloads directly.
  bsdtar -xf "${_pkgname}-${pkgver}-1.${CARCH}.rpm" -C "$pkgdir"

  # RHEL build-id symlink tree is meaningless on Arch.
  rm -rf "$pkgdir/usr/lib/.build-id"
  rmdir "$pkgdir/usr/lib" 2>/dev/null || true

  # Launcher replaces the RPM %post symlink; the desktop file's
  # Exec=grok-bot -- %U resolves to it. 'sand' is the app's former name
  # (the RPM obsoletes it and the desktop file registers its URI scheme).
  install -Dm755 "$srcdir/grok-bot.sh" "$pkgdir/usr/bin/grok-bot"
  ln -s grok-bot "$pkgdir/usr/bin/sand"

  # chrome-sandbox needs SUID only when unprivileged user namespaces are
  # unavailable; otherwise Electron uses userns and 0755 is correct.
  if ! { [[ -L /proc/self/ns/user ]] && unshare --user true; } 2>/dev/null; then
    chmod 4755 "$pkgdir/opt/Grok Bot/chrome-sandbox"
  fi

  # Shipped AppArmor profile; grok-bot.install loads/unloads it when
  # AppArmor is enabled. The file itself stays owned by pacman.
  install -Dm644 "$pkgdir/opt/Grok Bot/resources/apparmor-profile" \
    "$pkgdir/etc/apparmor.d/grok-bot"

  install -Dm644 "$pkgdir/opt/Grok Bot/LICENSE.electron.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  install -Dm644 "$pkgdir/opt/Grok Bot/LICENSES.chromium.html" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"

  # Desktop/mime/icon caches are refreshed by pacman hooks, not here.
}