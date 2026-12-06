pkgname=gitkraken-kepler-bin
pkgver=0.26.0
pkgrel=1
pkgdesc='Agentic development environment for managing coding tasks across repositories'
arch=('x86_64')
url='https://www.gitkraken.com/kepler'
license=('LicenseRef-proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'git'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libgcc'
  'libnotify'
  'libsecret'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'xdg-utils'
)
optdepends=(
  'libappindicator: system tray integration'
  'libpulse: PulseAudio support'
  'org.freedesktop.secrets: secure credential storage'
)
options=('!strip' '!debug')
_deb="${pkgname%-bin}-$pkgver-$CARCH.deb"
source=("$_deb::https://kepler.gitkraken.com/production/$pkgver/kepler-x64.deb")
noextract=("$_deb")
sha512sums=('08173eba050b805ac50f630db439df64f5acd6cbb7bace871ca1497405515d478efa6ed20bcde5f990731f960f33a2f70ee73134219384351467fffa1f79603a')

package() {
  local app="$pkgdir/usr/lib/kepler"
  local desktop="$pkgdir/usr/share/applications/kepler.desktop"
  local licenses="$pkgdir/usr/share/licenses/$pkgname"

  (
    set -o pipefail
    bsdtar -xOf "$srcdir/$_deb" data.tar.xz |
      bsdtar -xpf - -C "$pkgdir" --no-same-owner ./opt ./usr
  ) || return 1

  install -d "$pkgdir/usr/bin" "$pkgdir/usr/lib"
  mv "$pkgdir/opt/Kepler" "$app"
  rmdir "$pkgdir/opt"
  ln -s ../lib/kepler/kepler "$pkgdir/usr/bin/kepler"

  # Pacman handles updates and the Debian AppArmor profile targets /opt.
  rm "$app/resources/app-update.yml" "$app/resources/package-type" \
    "$app/resources/apparmor-profile"

  sed -i \
    -e 's|^Exec=/opt/Kepler/kepler |Exec=kepler |' \
    -e 's|^MimeType=x-scheme-handler/kepler;x-scheme-handler/kepler;$|MimeType=x-scheme-handler/kepler;|' \
    "$desktop"

  install -Dm644 -t "$licenses" "$app/LICENSE.electron.txt" "$app/LICENSES.chromium.html"
  printf 'GitKraken End User License Agreement\n%s\n' 'https://www.gitkraken.com/eula' \
    > "$licenses/EULA"
}
