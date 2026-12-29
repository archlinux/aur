# Maintainer: Christopher W. Topel <ctopel@gmail.com>
# AUR: muxo
#
# Muxo ships prebuilt binaries only (no source tarball), so this is a
# binary repack of the upstream .deb: the payload is a jpackage app-image
# (bundled JRE, libmpv/FFmpeg, SDL3 and CEF), unpacked as-is into /opt/muxo.

pkgname=muxo
pkgver=1.2.0
# Upstream build number, part of the release filename (not the version).
# Upstream builds differ per arch: x64=5534, arm64=5531.
_build=5534
pkgrel=1
pkgdesc="Media player for your own media servers"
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
source_aarch64=("https://www.muxoapp.com/downloads/linux/Muxo-$pkgver-5531-linux-arm64.deb")
sha256sums_x86_64=('d6c7a7d5c62054d5fabdbcf34d8dac035f1794497e891eb323313a6fa15b3116')
sha256sums_aarch64=('1bac4736217e5ad2f328b4454ee320d1752a5f0bf9fea6c9841cd3767efacfe7')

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