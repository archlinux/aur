# Maintainer: Christopher W. Topel <ctopel@gmail.com>
# AUR: muxo
#
# Muxo ships prebuilt binaries only (no source tarball), so this is a
# binary repack of the upstream .deb: the payload is a jpackage app-image
# (bundled JRE, libmpv/FFmpeg, SDL3 and CEF), unpacked as-is into /opt/muxo.

pkgname=muxo
pkgver=1.0.87
# Upstream build number, part of the release filename (not the version).
_build=5424
pkgrel=1
pkgdesc="Media player for your own Plex, Emby, Jellyfin, Silo and tofa servers"
arch=(x86_64 aarch64)
url="https://www.muxoapp.com"
# Upstream's AppStream metadata declares project_license=LicenseRef-proprietary;
# the app's own code is proprietary, third-party parts keep their licences
# (shipped in /usr/share/licenses/muxo).
license=(LicenseRef-proprietary)
depends=(
  alsa-lib
  at-spi2-core
  cairo
  cups
  dbus
  expat
  fontconfig
  gcc-libs
  glib2
  glibc
  libegl
  libgl
  libpulse
  libva
  libx11
  libxcomposite
  libxext
  libxfixes
  libxi
  libxkbcommon
  libxrandr
  libxrender
  libxtst
  libxcb
  libxdamage
  nspr
  nss
  mesa
  openssl
  pango
  systemd-libs
  zlib
  hicolor-icon-theme
)
# No java-runtime dependency: the jpackage image bundles its own JRE in
# /opt/muxo/lib/runtime (namcap's "java-runtime" error is a false positive on
# the bundled class files). No mpv/ffmpeg dependency either: both are bundled.

source_x86_64=("https://www.muxoapp.com/downloads/linux/Muxo-$pkgver-$_build-linux-x64.deb")
source_aarch64=("https://www.muxoapp.com/downloads/linux/Muxo-$pkgver-5421-linux-arm64.deb")
sha256sums_x86_64=('01a912a86b46e897161f2b6a55c33584dd266ddea292a7c5ea6ccaa10d075ef1')
sha256sums_aarch64=('7d0431a53ce3fb8bfb78969ec5515c06a18ac7ca8c81016725bd0e83267f61c5')

# Do not strip: the bundled JRE and skiko/JCEF natives are prebuilt binaries.
options=(!strip)

package() {
  cd "$srcdir"

  # The .deb is an ar archive; unpack its data member into the package root.
  ar x Muxo-"$pkgver"-*.deb
  tar -xf data.tar.xz -C "$pkgdir"

  # The deb carries its own docs at /usr/share/doc/muxo; AUR convention puts
  # licence texts under /usr/share/licenses instead, so move them there.
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/$pkgname"/* "$pkgdir/usr/share/licenses/$pkgname/"
  rmdir "$pkgdir/usr/share/doc/$pkgname" "$pkgdir/usr/share/doc"

  # /usr/bin/muxo is a relative symlink into /opt/muxo/bin/Muxo (shipped by
  # the deb); keep it as-is.
}