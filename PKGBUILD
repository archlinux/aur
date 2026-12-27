# Maintainer: AceRound <support@aceround.app>
#
# AceRound is closed source. Release CI builds the official .deb and uploads it
# to dl.aceround.app; this -bin package repackages that .deb.
#
# pkgver and sha256sums are rewritten and pushed to the AUR by the release workflow
# (publish-aur-oversea in .github/workflows/desktop-release.yml). Do not edit them by hand.
pkgname=aceround-bin
pkgver=0.3.42
pkgrel=1
pkgdesc="AceRound — Real-time Interview Copilot and OA Copilot (community-supported Linux edition)"
arch=('x86_64')
url="https://www.aceround.app/en/doc/linux-support"
license=('LicenseRef-proprietary')
depends=('webkit2gtk-4.1' 'gtk3' 'libpulse')
optdepends=(
  'spectacle: KDE Wayland screenshot capture'
  'grim: wlroots Wayland (Hyprland / Sway) screenshot capture'
  'imagemagick: X11 screenshot capture (import)'
  'maim: X11 screenshot capture fallback'
  'scrot: X11 screenshot capture fallback'
)
provides=('aceround')
conflicts=('aceround')
options=('!strip' '!debug')
install="${pkgname}.install"
source=("aceround-exam-${pkgver}-amd64.deb::https://dl.aceround.app/desktop/aceround-exam-${pkgver}-amd64.deb")
noextract=("aceround-exam-${pkgver}-amd64.deb")
sha256sums=('7f3a6e45afe7a88f28402ffc7b7e238bdc004973942681882b8c14ff4b92a056')

package() {
  cd "$srcdir"
  bsdtar -xf "aceround-exam-${pkgver}-amd64.deb"
  bsdtar -xf data.tar.*

  install -Dm755 "usr/bin/aceround" "$pkgdir/usr/bin/aceround"
  install -Dm644 "usr/share/applications/aceround.desktop" \
    "$pkgdir/usr/share/applications/aceround.desktop"

  for icon in usr/share/icons/hicolor/*/apps/aceround.png; do
    [[ -e "$icon" ]] || continue
    install -Dm644 "$icon" "$pkgdir/$icon"
  done
}
