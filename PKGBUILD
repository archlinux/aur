# Contributor: Joel Tony <github at jaytau dot com>

pkgname=turnstone-bin
_pkgname=turnstone
pkgver=0.92.4
pkgrel=1
pkgdesc='Local-first desktop app for AI agents (prebuilt binary)'
arch=('x86_64')
url='https://myturnstone.ai'
# Proprietary; see https://myturnstone.ai/terms. Bundles Electron, Chromium,
# Cua computer-use driver, Sunshine, and moonlight-web-stream components.
license=('LicenseRef-Turnstone')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'curl'
  'dbus'
  'expat'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcap'
  'libcups'
  'libdrm'
  'libgcc'
  'libnotify'
  'libpipewire'
  'libpulse'
  'libsecret'
  'libva'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'libxss'
  'libxtst'
  'mesa'
  'nspr'
  'nss'
  'openssl-3'
  'pango'
  'systemd-libs'
  'wayland'
  'xdg-utils'
)
optdepends=(
  'libappindicator: system tray icon support'
  'noto-fonts-cjk: CJK font rendering'
  'org.freedesktop.secrets: encrypted credential storage via system keyring'
  'xdg-desktop-portal: Wayland screen sharing support'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
noextract=("Turnstone-$pkgver-amd64.deb")
source=(
  "https://releases.myturnstone.ai/linux/stable/Turnstone-$pkgver-amd64.deb"
  '60-turnstone-input.rules'
  'turnstone-input.conf'
)
sha512sums=(
  '22d601c34e0c97d25368be75127e57efc03439cd46fd769a8f42ad438ff18fbc5ef2498984f56ef5858d30d0f923ff4c12f6cffb902ce87b1f3b7f2793777eb1'
  '97bd756a973432c190a3e6b7be002466719690cb58334842a0b06174a72f84f9d4ef84e86219823a65475bd61a4f04280639ab20a1cb7eeb22b1e8e2c0fb010b'
  'a9b069ed121ffeee887e0583d8cb46035ecf1fa90a26a4ecb3aa11ff03178b2b08621f6676db6b2350f290694c04aabcf36f2ce3e0813a76dde9a33555edb112'
)

package() {
  bsdtar -xOf "$srcdir/Turnstone-$pkgver-amd64.deb" 'data.tar.*' | bsdtar -xf - -C "$pkgdir"

  # Drop Debian-specific files and disable the .deb auto-updater since pacman
  # manages updates (installsDesktopUpdates() only enables updates for "deb").
  rm -rf "$pkgdir/usr/share/doc"
  rm -f "$pkgdir/opt/Turnstone/resources/apparmor-profile"
  rm -f "$pkgdir/opt/Turnstone/resources/app-update.yml"
  printf 'pacman\n' > "$pkgdir/opt/Turnstone/resources/package-type"

  # Fix executable bit on bundled license text files.
  chmod 644 "$pkgdir/opt/Turnstone/resources/remote-desktop/prepared/licenses/"*

  # Arch enables unprivileged user namespaces; keep chrome-sandbox non-SUID.
  chmod 755 "$pkgdir/opt/Turnstone/chrome-sandbox"

  # Symlink launcher binary and normalize desktop entry.
  install -dm755 "$pkgdir/usr/bin"
  ln -s /opt/Turnstone/turnstone "$pkgdir/usr/bin/turnstone"
  sed -i 's|^Exec=/opt/Turnstone/turnstone  *%U|Exec=/usr/bin/turnstone %U|' \
    "$pkgdir/usr/share/applications/turnstone.desktop"

  # Allow the active desktop session to access /dev/uinput for screen sharing.
  install -Dm644 "$srcdir/60-turnstone-input.rules" \
    -t "$pkgdir/usr/lib/udev/rules.d/"
  install -Dm644 "$srcdir/turnstone-input.conf" \
    -t "$pkgdir/usr/lib/modules-load.d/"

  # Install bundled third-party licenses.
  install -Dm644 \
    "$pkgdir/opt/Turnstone/LICENSE.electron.txt" \
    "$pkgdir/opt/Turnstone/LICENSES.chromium.html" \
    -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 \
    "$pkgdir/opt/Turnstone/resources/computer-use/linux-x64/LICENSE.md" \
    "$pkgdir/usr/share/licenses/$pkgname/cua-driver-LICENSE.md"
  install -Dm644 \
    "$pkgdir/opt/Turnstone/resources/remote-desktop/prepared/licenses/"* \
    -t "$pkgdir/usr/share/licenses/$pkgname/remote-desktop/"
}
