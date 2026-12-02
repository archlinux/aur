# Maintainer: Beriholic <hi@beriholic.cv>

pkgname=milkfrog-music-bin
pkgver=0.3.3
pkgrel=1
pkgdesc='第三方网易云音乐桌面客户端'
arch=('x86_64' 'aarch64')
url='https://github.com/MilkFrogDevGroup/milkfrog-music'
license=('AGPL-3.0-only')

# MyGo loads these with purego at run time, so list every library the app
# opens directly rather than relying on gtk3's transitive dependencies.
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'gsettings-desktop-schemas'
  'gtk3'
  'gtk-layer-shell'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libdbusmenu-gtk3'
  'libepoxy'
  'libglvnd'
  'libpulse'
  'libsecret'
  'libx11'
  'pango'
)

optdepends=(
  'deno: solve YouTube player challenges for yt-dlp'
  'ffmpeg: optional MP3 fallback when direct YouTube AAC is unavailable'
  'gnome-keyring: keep the NetEase login session'
  'yt-dlp: search YouTube for songs NetEase does not have'
)

provides=('milkfrog-music')
conflicts=('milkfrog-music')

# `mygo build` already stripped the binary, so there is nothing left to strip
# or to put in a debug package; stripping a cross-built binary would fail too.
options=('!strip' '!debug')

# The release job already builds the pacman package with scripts/arch/build.sh,
# so this package unpacks that one instead of rebuilding it: the binary, the
# desktop file, the icon and the licence notices all come from the same
# `mygo build` stage the other download formats use.
# The -1 here is the pkgrel of the package `scripts/arch/build.sh` makes, not
# this package's pkgrel: release files keep that number whatever pkgrel this
# PKGBUILD carries for a packaging-only rebuild.
_artifact="milkfrog-music-${pkgver}-1"
source_x86_64=("${_artifact}-x86_64.pkg.tar.zst::${url}/releases/download/v${pkgver}/${_artifact}-x86_64.pkg.tar.zst")
source_aarch64=("${_artifact}-aarch64.pkg.tar.zst::${url}/releases/download/v${pkgver}/${_artifact}-aarch64.pkg.tar.zst")
sha256sums_x86_64=('bcb17735253e3e2592745f49c92fde67540a621456f72754d843378d5285fb7e')
sha256sums_aarch64=('20511549c9eccc057802c0d1205ca15f4a4d43b9f796c77a2e47dd5dd7bbf0c2')

package() {
  # Only usr/: .PKGINFO, .MTREE and .BUILDINFO belong to the upstream package,
  # not to this one, and makepkg would ship them as stray files.
  bsdtar -xf "$srcdir/${_artifact}-${CARCH}.pkg.tar.zst" -C "$pkgdir" usr
}
