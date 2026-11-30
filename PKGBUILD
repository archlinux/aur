# Maintainer: Alvaro Parker <AlvaroParker at users dot noreply dot github dot com>
# Unofficial package of the prebuilt Linux release. Report packaging problems to
# https://github.com/AlvaroParker/ardia-bin, not to the Ardia project.

pkgname=unofficial-ardia-bin
pkgver=0.2.49
pkgrel=1
pkgdesc="Chromium-based browser with a tab sidebar (unofficial package of the official binaries)"
arch=('x86_64')
url="https://ardia.dev"
license=('GPL-3.0-only')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bash'
  'cairo'
  'dbus'
  'expat'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libgcc'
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
  'polkit'
  'systemd-libs'
  'ttf-liberation'
  'xdg-utils'
)
optdepends=(
  'gtk4: alternative GTK toolkit'
  'kwallet: store passwords in KWallet'
  'libpipewire: screen sharing on Wayland'
  'libpulse: PulseAudio output'
  'libsecret: store passwords in a Secret Service keyring'
  'libva: hardware video acceleration'
  'polkit-gnome: polkit agent, needed to reveal saved passwords'
  'polkit-kde-agent: polkit agent for KDE Plasma'
  'qt5-base: Qt 5 theme integration'
  'qt6-base: Qt 6 theme integration'
  'speech-dispatcher: text-to-speech'
)
provides=("ardia=$pkgver")
conflicts=('ardia' 'ardia-bin')
options=('!strip' '!debug')
source=("https://github.com/ardia-browser/ardia/releases/download/v$pkgver/Ardia-$pkgver-linux-x64.tar.xz")
sha256sums=('4e070d9accade938450f26575eb71f97e81bf774acbe38764c6e44d9d7aeec54')

package() {
  ardia/install.sh --prefix /usr --destdir "$pkgdir"

  # Chromium's fallback sandbox, for kernels without unprivileged user namespaces.
  chmod 4755 "$pkgdir/usr/lib/ardia/chrome-sandbox"

  # Drop the polkit action that lets Ardia replace its own files as root without
  # a password. pacman owns them here. Upstream's .rpm leaves it out as well.
  sed -i '/<action id="dev\.ardia\.linux\.update">/,/<\/action>/d' \
    "$pkgdir/usr/share/polkit-1/actions/dev.ardia.linux.policy"
}
