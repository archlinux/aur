# Maintainer: Nicolas Ramirez-Diaz <support at tephro dot chat>
# The AUR's tephro-client-bin, written by `make distros CLIENT=X.Y.Z` from
# deploy/aur/PKGBUILD.in. Edit the template in the Tephro repository,
# not the copy on the AUR. `make release-client-arch` builds the downloadable
# tephro-client package from it too.
#
# The release's own .deb, unpacked: the same files the .deb and the .rpm
# install. The hash comes from the release's SHA256SUMS after its OpenPGP
# signature verified.
pkgname=tephro-client-bin
pkgver=0.28.0
pkgrel=1
pkgdesc="Self-hosted group chat client: text, voice, video and screen sharing (release build)"
arch=('x86_64')
url="https://tephro.chat"
license=('AGPL-3.0-or-later')
# What the binary links. The rest it opens at run time when there: the
# optdepends, which a desktop has already.
depends=('glibc' 'glib2' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'hicolor-icon-theme')
optdepends=(
  'vulkan-icd-loader: drawing the window through Vulkan'
  'wayland: a Wayland session'
  'libglvnd: EGL for screen capture'
  'mesa: GBM for screen capture'
  'pipewire: screen sharing and per-application stream audio'
  'libpulse: sound through PulseAudio or PipeWire'
  'alsa-lib: sound through ALSA'
  'libva: hardware video encoding'
  'libx11: screen capture under X11'
  'libxext: screen capture under X11'
  'libxfixes: screen capture under X11'
  'libxdamage: screen capture under X11'
  'libxcomposite: screen capture under X11'
  'libxrandr: screen capture under X11'
  'xdg-desktop-portal: screen sharing under Wayland'
  'xdg-utils: opening links'
)
provides=('tephro-client')
conflicts=('tephro-client')
# The binary as the release's SHA256SUMS lists it: already stripped.
options=('!strip' '!debug')
install=tephro-client.install
source=("tephro-client_${pkgver}_amd64.deb::https://gitlab.com/encenillo/tephro/-/releases/client%2Fv${pkgver}/downloads/tephro-client_${pkgver}_amd64.deb")
sha256sums=('d5924fd1273f52abc07525eb9a9cb649c51b1869b07adec4f522f0d18c880deb')

package() {
  bsdtar --no-same-owner -xf data.tar.gz -C "$pkgdir" ./usr/bin ./usr/share/applications ./usr/share/icons
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  bsdtar --no-same-owner -xf data.tar.gz -C "$srcdir" ./usr/share/doc/tephro-client
  install -m644 "$srcdir"/usr/share/doc/tephro-client/*.txt "$pkgdir/usr/share/licenses/$pkgname/"
}
