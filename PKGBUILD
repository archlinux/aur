# Maintainer: tranquil <tranquil-tr0 at proton dot me>
# Contributor: Alvaro Parker <AlvaroParker at users dot noreply dot github dot com>

pkgname=ardia-nightly-bin
# Upstream's hyphen is dropped, not turned into "_", so nightlies sort before the stable release
pkgver=0.2.53nightly.7
pkgrel=1
pkgdesc="Chromium browser with Arc's sidebar and Dia's polish (nightly, unofficial package)"
# aarch64 is untested
arch=('x86_64' 'aarch64')
url="https://ardia.dev"
license=('GPL-3.0-only')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bash'
  'bubblewrap'
  'cairo'
  'curl'
  'dbus'
  'expat'
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcrypto.so=3-64'
  'libcups'
  'libgcc'
  'libssl.so=3-64'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'openssl'
  'pango'
  'polkit'
  'systemd-libs'
  'ttf-liberation'
  'vulkan-icd-loader'
  'wayland'
  'xdg-utils'
)
optdepends=(
  'gtk4: alternative GTK toolkit'
  'kwallet: store passwords in KWallet'
  'libpipewire: screen sharing on Wayland sessions'
  'libpulse: PulseAudio output'
  'libsecret: store passwords in a Secret Service keyring'
  'libva: hardware video acceleration'
  'polkit-gnome: polkit agent, needed to reveal saved passwords'
  'polkit-kde-agent: polkit agent for KDE Plasma'
  'qt5-base: Qt 5 theme integration'
  'qt6-base: Qt 6 theme integration'
  'speech-dispatcher: text-to-speech'
  'xorg-xwayland: needed to run on Wayland sessions'
)
provides=("ardia=$pkgver")
conflicts=('ardia' 'ardia-bin' 'unofficial-ardia-bin')
options=('!strip' '!debug')
_tag="${pkgver/nightly/-nightly}"
source_x86_64=("https://github.com/ardia-browser/ardia/releases/download/v$_tag/Ardia-$_tag-linux-x64.tar.xz")
source_aarch64=("https://github.com/ardia-browser/ardia/releases/download/v$_tag/Ardia-$_tag-linux-arm64.tar.xz")
sha256sums_x86_64=('a7b8cd01dff340e34a0f59bfb66f17d758f73987ce1384246cdaa3fd87ec77e5')
sha256sums_aarch64=('01092a127241d4bded343ae0632c4594fdbef4f4a0cf778561a9c8429aff30af')

package() {
  ardia/install.sh --prefix /usr --destdir "$pkgdir"

  # Chromium's fallback sandbox, for kernels without unprivileged user namespaces.
  chmod 4755 "$pkgdir/usr/lib/ardia/chrome-sandbox"

  # Drop the polkit action that lets Ardia replace its own files as root without
  # a password. pacman owns them here.
  sed -i '/<action id="dev\.ardia\.linux\.update">/,/<\/action>/d' \
    "$pkgdir/usr/share/polkit-1/actions/dev.ardia.linux.policy"
  if grep -q 'dev\.ardia\.linux\.update' \
    "$pkgdir/usr/share/polkit-1/actions/dev.ardia.linux.policy"; then
    printf '%s\n' "dev.ardia.linux.update polkit action was not removed" >&2
    return 1
  fi

  # Tells Ardia that pacman owns the install, so it points to pacman for updates.
  printf '%s\n' pacman > "$pkgdir/usr/lib/ardia/package-manager"
}
