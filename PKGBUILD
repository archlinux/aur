# Maintainer: czyt <czytcn@gmail.com>

pkgname=bowel-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="Desktop client for the mihomo proxy core, for non-commercial use"
arch=('x86_64' 'aarch64')
url="https://github.com/21stware/bowel"
license=('PolyForm-Noncommercial-1.0.0')
# The app is written in Go with GTK 3 and WebKitGTK, which it loads when it
# opens its window; the mihomo core it drives is a program of its own.
depends=('glibc' 'gtk3' 'hicolor-icon-theme' 'webkit2gtk-4.1')
optdepends=(
  'gtk-layer-shell: put the window of the app in the layer shell of Wayland'
)
provides=('bowel')
conflicts=('bowel' 'bowel-git')
# The program of the release is already stripped; stripping it again may break it.
options=('!strip' '!debug')

# The version of the mihomo core that the release carries. The core is under
# the GPL, which asks for its source to be offered with it.
_mihomo_ver=1.19.35

# The release carries the client as a Debian package for each architecture.
_deb_x86_64="bowel_${pkgver}_amd64.deb"
_deb_aarch64="bowel_${pkgver}_arm64.deb"

source=(
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/21stware/bowel/v${pkgver}/LICENSE"
  "PACKAGING-EXCEPTION.md::https://raw.githubusercontent.com/21stware/bowel/v${pkgver}/PACKAGING-EXCEPTION.md"
  "mihomo-v${_mihomo_ver}-source.tar.gz::https://github.com/21stware/bowel/releases/download/v${pkgver}/mihomo-v${_mihomo_ver}-source.tar.gz"
)
source_x86_64=("${_deb_x86_64}::https://github.com/21stware/bowel/releases/download/v${pkgver}/${_deb_x86_64}")
source_aarch64=("${_deb_aarch64}::https://github.com/21stware/bowel/releases/download/v${pkgver}/${_deb_aarch64}")
noextract=("${_deb_x86_64}" "${_deb_aarch64}")
sha256sums=('7b515887b3f49b35cfde09b4cdcf8680822fa13f1c24cc6077aea4543fd9b269'
            '97b7c2f483c4a91aab9dd93e796d7c7993c57ad312a7f466cf792813e8492e57'
            'e12ba99db5c0d551c32d1701e86e06827942c2e87e675570cdcffacc08fa5647')
sha256sums_x86_64=('c768f0146ddc74bc45b43067252ded286c0de629856d32c9537a37ff772f08f9')
sha256sums_aarch64=('fcb9684a302cd3836d7617fe34416420b7e17ed8c5143f9b9791eb1f47d56472')

package() {
  local deb_var="_deb_${CARCH}"
  local deb="${!deb_var}"

  # Do not assume a compression for the payload of the Debian package: look
  # the member up instead.
  local data_archive
  data_archive="$(bsdtar -tf "${srcdir}/${deb}" | sed -n '/^data\.tar\./{p;q;}')"
  if [[ -z "${data_archive}" ]]; then
    echo "Could not find data.tar.* in ${deb}" >&2
    return 1
  fi

  # The Debian package holds the app in /opt/bowel, next to the fonts, the
  # rule data and the core it drives, and its desktop entry and its icons
  # where the desktop of Arch Linux looks for them.
  bsdtar -xOf "${srcdir}/${deb}" "${data_archive}" |
    bsdtar --no-same-owner -xf - -C "${pkgdir}"

  # Arch Linux keeps programs in /usr, and the app looks for the fonts, the
  # rule data and the core next to the program itself.
  install -d "${pkgdir}/usr/lib"
  mv "${pkgdir}/opt/bowel" "${pkgdir}/usr/lib/bowel"
  rmdir "${pkgdir}/opt"

  # The command of the app, which the desktop entry does not name.
  install -d "${pkgdir}/usr/bin"
  ln -s ../lib/bowel/bowel "${pkgdir}/usr/bin/bowel"

  # The desktop entry of the app runs it by the path of the Debian package.
  # Keep any launch arguments the entry supplies, such as %U.
  sed -i 's|^Exec=/opt/bowel/bowel\([[:space:]].*\)\?$|Exec=/usr/bin/bowel\1|' \
    "${pkgdir}/usr/share/applications/bowel.desktop"
  grep -q '^Exec=/usr/bin/bowel' \
    "${pkgdir}/usr/share/applications/bowel.desktop" || {
    echo 'Could not rewrite the Exec line of the desktop entry' >&2
    return 1
  }

  # The licence of the app, and the exception of the licensor that allows
  # packaging it: the terms ask every package to carry both.
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/PACKAGING-EXCEPTION.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/PACKAGING-EXCEPTION.md"

  # The source of the mihomo core, whose licence (GPL-3.0) asks for it to be
  # offered with the program.
  install -Dm644 "${srcdir}/mihomo-v${_mihomo_ver}-source.tar.gz" \
    "${pkgdir}/usr/src/${pkgname}/mihomo-v${_mihomo_ver}-source.tar.gz"
}
