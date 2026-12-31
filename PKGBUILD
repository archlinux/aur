# Maintainer: Anders Thomsen

pkgname=proper-karaoke-booth-bin
_pkgname=proper-karaoke-booth
pkgver=1.5.0
pkgrel=1
pkgdesc='KaraBooth: local-first karaoke host and singer display'
arch=('x86_64')
url='https://github.com/thepropervolume/proper-karaoke-booth'
# The bundled branding, backdrop video and audio are reserved separately from the
# MPL-licensed code; see LICENSING.md and TRADEMARKS.md.
license=('MPL-2.0' 'LicenseRef-TPV-Branding-and-Media')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'ffmpeg'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libgcc'
  'libnotify'
  'libsecret'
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
# The desktop package bundles the same karabooth-cli command as the standalone CLI.
provides=("$_pkgname=$pkgver" "karabooth-cli=$pkgver")
conflicts=("$_pkgname" 'karabooth-cli')
options=('!strip' '!debug')
install="$pkgname.install"
_raw="https://raw.githubusercontent.com/thepropervolume/proper-karaoke-booth/v$pkgver"
source=(
  "https://release.thepropervolume.com/booth/v$pkgver/Proper-Karaoke-Booth-$pkgver-linux-amd64.deb"
  "LICENSE-$pkgver::$_raw/LICENSE"
  "LICENSING-$pkgver.md::$_raw/LICENSING.md"
  "TRADEMARKS-$pkgver.md::$_raw/TRADEMARKS.md"
)
noextract=("Proper-Karaoke-Booth-$pkgver-linux-amd64.deb")
sha256sums=('210b9b3ffb8ba70a3b3a6eaa0ba5d0f9c29c11abd73e2e6b9dea0ec8ccc2b46c'
            '1f256ecad192880510e84ad60474eab7589218784b9a50bc7ceee34c2b91f1d5'
            '8cd55de04c0f8d8097bc4e17f3258aafbf427dd348e2a9b65a38f41f7589c594'
            '41d8a62b595a3b6b82f5942a7d224e9b4c7649b570b2e03a53a08fca062bf35b')

package() {
  local app="$pkgdir/opt/$_pkgname"
  local completions="$app/resources/control/completions"
  local licenses="$pkgdir/usr/share/licenses/$pkgname"

  bsdtar -xOf "Proper-Karaoke-Booth-$pkgver-linux-amd64.deb" data.tar.xz |
    bsdtar -xJf - --no-same-owner -C "$pkgdir"

  # The .deb creates this link, and sets the sandbox mode, in its postinst.
  ln -s "/opt/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  # Needed on kernels without unprivileged user namespaces, such as linux-hardened.
  chmod 4755 "$app/chrome-sandbox"

  install -Dm644 "$completions/karabooth-cli.bash" \
    "$pkgdir/usr/share/bash-completion/completions/karabooth-cli"
  install -Dm644 "$completions/_karabooth-cli" \
    "$pkgdir/usr/share/zsh/site-functions/_karabooth-cli"
  install -Dm644 "$completions/karabooth-cli.fish" \
    "$pkgdir/usr/share/fish/vendor_completions.d/karabooth-cli.fish"

  install -Dm644 "LICENSE-$pkgver" "$licenses/LICENSE"
  install -Dm644 "LICENSING-$pkgver.md" "$licenses/LICENSING.md"
  install -Dm644 "TRADEMARKS-$pkgver.md" "$licenses/TRADEMARKS.md"
  ln -s "/opt/$_pkgname/LICENSE.electron.txt" "$licenses/LICENSE.electron.txt"
  ln -s "/opt/$_pkgname/LICENSES.chromium.html" "$licenses/LICENSES.chromium.html"
}
