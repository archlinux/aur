# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

pkgname=osert-suite-bin
_name=osert-suite
pkgver=20270102.103200
pkgrel=1
pkgdesc='Intercepting proxy and web app security testing suite'
arch=('x86_64' 'aarch64')
url='https://github.com/osert-org/osert-suite'
# OSERT Suite itself is AGPL-3.0 (the project states "v3.0", with no "or later").
# The AppImage also carries its own runtime and tools under their own licences:
# Temurin JDK (GPL-2.0 with Classpath Exception), OWASP ZAP (Apache-2.0),
# Chromium (BSD-3-Clause and others), BouncyCastle and Brotli (MIT).
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'fontconfig'
  'gcc-libs'
  'glib2'
  'glibc'
  'hicolor-icon-theme'
  'libcups'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'libxrender'
  'libxtst'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
)
# The x86_64 AppImage carries its own Chromium and chromedriver. The aarch64 one
# has none (upstream builds no Chromium for 64-bit ARM Linux) and uses the
# system's; Arch's chromium package ships chromedriver as well.
depends_aarch64=('chromium')
makedepends=('libarchive')
optdepends=(
  'python: brands the testing browser window with the OSERT Suite icon'
  'xdg-utils: open links in the default browser'
)
provides=("${_name}=${pkgver}")
conflicts=("${_name}" 'open-suite' 'open-suite-bin')
replaces=('open-suite-bin')
# Everything in the AppImage is prebuilt: stripping would only risk breaking the
# bundled JDK and Chromium and would not shrink anything useful.
options=('!strip' '!debug')

# Upstream tags are build timestamps (YYYYMMDD-HHMMSS). A pkgver may not contain
# a hyphen, so the tag's hyphen is written as a dot in pkgver and undone here.
_tag="${pkgver/./-}"
_appimage="${pkgname}-${pkgver}-${CARCH}.AppImage"
noextract=("${pkgname}-${pkgver}-x86_64.AppImage"
           "${pkgname}-${pkgver}-aarch64.AppImage")
source=('osert-suite.desktop')
source_x86_64=("${pkgname}-${pkgver}-x86_64.AppImage::${url}/releases/download/${_tag}/osert-suite-linux-x64.appimage")
source_aarch64=("${pkgname}-${pkgver}-aarch64.AppImage::${url}/releases/download/${_tag}/osert-suite-linux-arm64.appimage")
sha256sums=('b818c0a678b592a386cd986b34ce540ea1d7b0ea0c09eb2a7313b8785100796f')
sha256sums_x86_64=('fc709df1b527bbb7f0b3f503406041b476ce383ac93ba6101514e76409c11b05')
sha256sums_aarch64=('a693e004477298ada22587c4ec3b8abe0cb4495e725f3efb65580e318fbab41e')

prepare() {
  cd "${srcdir}"

  # Unpack the AppImage instead of installing it as a single file: no FUSE is
  # needed at run time, pacman tracks every file, and the desktop entry and
  # icons are installed the way Arch expects. This only unpacks the squashfs
  # image; the application is not started.
  chmod +x "${_appimage}"
  "./${_appimage}" --appimage-extract >/dev/null

  # The release is identified by the jar inside it. If it does not match
  # pkgver, the tag in the source URL and the packaged build have drifted apart.
  if [[ ! -f "squashfs-root/usr/lib/app/osertsuite_${_tag}.jar" ]]; then
    error "AppImage does not contain build ${_tag}; check pkgver and the release tag"
    return 1
  fi
}

package() {
  local _root="${srcdir}/squashfs-root"
  local _dest="${pkgdir}/opt/${_name}"

  # Application tree. AppRun resolves its own location, so it works unchanged
  # from /opt. It picks the HiDPI scale and the window-manager workaround that
  # Swing needs under tiling compositors, then starts the bundled runtime.
  install -d "${_dest}"
  cp -a "${_root}/AppRun" "${_root}/usr" "${_dest}/"

  # The extracted tree has 0700 directories and group-writable files. Make it
  # world-readable and not group-writable, keeping the executable bits.
  chmod -R go-w,a+rX "${_dest}"

  # Command in PATH (AppRun follows the symlink to find its real directory).
  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/${_name}/AppRun" "${pkgdir}/usr/bin/osertsuite"

  # Desktop entry.
  install -Dm644 "${srcdir}/osert-suite.desktop" \
    "${pkgdir}/usr/share/applications/osertsuite.desktop"

  # Icons at every size the application ships, taken from the release jar.
  local _icons="${srcdir}/icons" _size
  install -d "${_icons}"
  bsdtar -xf "${_root}/usr/lib/app/osertsuite_${_tag}.jar" -C "${_icons}" \
    'osertsuite/ui/icons/*.png'
  for _size in 16 24 32 48 64 128 256; do
    install -Dm644 "${_icons}/osertsuite/ui/icons/osertsuite_${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/osertsuite.png"
  done
}
