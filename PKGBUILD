# Maintainer: czyt <czytcn@gmail.com>

pkgname=incipit-bin
# The upstream names its pre-releases with a hyphen, which a package may not
# carry; a tilde sorts before the final release, as the hyphen does there.
pkgver=1.0.0~alpha.12
pkgrel=1
pkgdesc="Quiet, local-first writing workspace in Markdown"
arch=('x86_64' 'aarch64')
url="https://incipit.elm.fm"
# The code of the app is under the AGPL; its name and its pictures are not,
# and stay with their owner.
license=('AGPL-3.0-only')
# The app is written in Go and draws its window with GTK 3, which it loads
# when it opens that window.
depends=('glibc' 'gtk3' 'hicolor-icon-theme')
optdepends=(
  'gtk-layer-shell: put the window of the app in the layer shell of Wayland'
  'libayatana-appindicator: tray icon of the app'
  'libsecret: keep secrets in the keyring of the desktop'
)
provides=('incipit')
conflicts=('incipit' 'incipit-git')
# The program of the release is already stripped; stripping it again may break it.
options=('!strip' '!debug')

# The release names its files with the version of the tag, in which the
# hyphen of a pre-release is a dot.
_tag="v${pkgver/\~/-}"
_deb_version="${pkgver/\~/.}"
_deb_x86_64="incipit_${_deb_version}_amd64.deb"
_deb_aarch64="incipit_${_deb_version}_arm64.deb"

source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/caelyreth/incipit/${_tag}/LICENSE")
source_x86_64=("${_deb_x86_64}::https://github.com/caelyreth/incipit/releases/download/${_tag}/${_deb_x86_64}")
source_aarch64=("${_deb_aarch64}::https://github.com/caelyreth/incipit/releases/download/${_tag}/${_deb_aarch64}")
noextract=("${_deb_x86_64}" "${_deb_aarch64}")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('b744161b5e72d117f88191504c339b31ecf29430171b996ca2b347ceb941ff15')
sha256sums_aarch64=('4b3a0fab699080c2dbd727cd5221828c2905e40ef4fa901b29d4c6627e9ef40a')

package() {
  local _deb_var="_deb_${CARCH}"
  local _deb="${!_deb_var}"

  # Do not assume a compression for the payload of the Debian package: look
  # the member up instead.
  local _data_member
  _data_member=$(bsdtar -tf "${srcdir}/${_deb}" | sed -n '/^data\.tar\./{p;q;}')
  [[ -n "$_data_member" ]] || { echo "the deb has no data archive" >&2; return 1; }

  # The Debian package holds the app in /opt/incipit and its desktop entry
  # and its icons where the desktop of Arch Linux looks for them.
  bsdtar -xOf "${srcdir}/${_deb}" "$_data_member" |
    bsdtar --no-same-owner -xf - -C "${pkgdir}" || return 1

  # Arch Linux keeps programs in /usr, and the app looks for the file that
  # tells it what it ships next to the program itself.
  install -dm755 "${pkgdir}/usr/lib"
  mv "${pkgdir}/opt/incipit" "${pkgdir}/usr/lib/incipit"
  rmdir "${pkgdir}/opt"

  # The command of the app, which the desktop entry does not name.
  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../lib/incipit/incipit "${pkgdir}/usr/bin/incipit"

  # The desktop entry of the app runs it by the path of the Debian package.
  sed -i 's|^Exec=/opt/incipit/incipit$|Exec=/usr/bin/incipit|' \
    "${pkgdir}/usr/share/applications/incipit.desktop"

  # The licence of the app.
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
