# Maintainer: czyt <czytcn@gmail.com>

pkgname=yoji-bin
pkgver=0.1.14
pkgrel=1
pkgdesc="Desktop app for tasks, calendar, inbox and AI agents, on a Convex backend you own"
arch=('x86_64')
url="https://github.com/firecrawl/yoji"
license=('Apache-2.0')
# The app is an Electron program: it needs the libraries of Chromium and of
# GTK, and the parts of the system it talks to. It ships the code of its own
# backend and runs it with the Node of Electron, so it needs no Node of the
# system.
depends=(
  'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'fontconfig'
  'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libcups'
  'libgcc' 'libnotify' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage'
  'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss'
  'pango' 'systemd-libs' 'xdg-utils'
)
optdepends=('libsecret: keep the sign-in in the keyring of the desktop')
provides=('yoji')
conflicts=('yoji' 'yoji-git')
# The program of the release is already stripped; stripping it again may break it.
options=('!strip' '!debug')

# The release carries the app as a Debian package. Only the x86_64 build of it
# exists; the arm64 build of the release is for macOS.
_deb="yoji_${pkgver}_amd64.deb"
source_x86_64=("${_deb}::https://github.com/firecrawl/yoji/releases/download/v${pkgver}/${_deb}")
noextract=("${_deb}")
sha256sums_x86_64=('516f576a987a6e8165aea976ba58a477b638dc92a9d1cb2904c1e2e3d73de97c')

package() {
  local _deb="yoji_${pkgver}_amd64.deb"

  # Do not assume a compression for the payload of the Debian package: look
  # the member up instead.
  local _data_member
  _data_member=$(bsdtar -tf "${srcdir}/${_deb}" | sed -n '/^data\.tar\./{p;q;}')
  [[ -n "$_data_member" ]] || { echo "the deb has no data archive" >&2; return 1; }

  # The Debian package holds the app in /opt/yoji, next to the resources it
  # loads, and its desktop entry and its icons where the desktop of Arch
  # Linux looks for them.
  bsdtar -xOf "${srcdir}/${_deb}" "$_data_member" |
    bsdtar --no-same-owner -xf - -C "${pkgdir}" || return 1

  # Arch Linux keeps programs in /usr, and the app looks for its resources
  # next to the program itself.
  install -dm755 "${pkgdir}/usr/lib"
  mv "${pkgdir}/opt/yoji" "${pkgdir}/usr/lib/yoji"
  rmdir "${pkgdir}/opt"

  # The command of the app, which the desktop entry does not name.
  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../lib/yoji/yoji "${pkgdir}/usr/bin/yoji"

  # The desktop entry of the app runs it by the path of the Debian package.
  sed -i 's|^Exec=/opt/yoji/yoji %U$|Exec=/usr/bin/yoji %U|' \
    "${pkgdir}/usr/share/applications/yoji.desktop"

  # Keep the shipped AppArmor profile aligned with the relocated program.
  sed -i 's|"/opt/yoji/yoji"|"/usr/lib/yoji/yoji"|' \
    "${pkgdir}/usr/lib/yoji/resources/apparmor-profile"

  # The licence of the app, and the notices of the parts it ships: the licence
  # asks every package that carries them to keep them.
  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  cp -a "${pkgdir}/usr/lib/yoji/resources/licenses/." \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -Dm644 "${pkgdir}/usr/lib/yoji/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${pkgdir}/usr/lib/yoji/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

  # The changelog of the Debian package tells nothing about the app.
  rm -r "${pkgdir}/usr/share/doc"

  chmod -R u=rwX,go=rX "${pkgdir}"

  # Electron's SUID sandbox helper, for kernels without unprivileged user
  # namespaces; the Debian postinst would set this after checking the kernel.
  chmod 4755 "${pkgdir}/usr/lib/yoji/chrome-sandbox"
}
