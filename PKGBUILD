# Maintainer: 4s3ti <4s3ti@4s3ti.net>

_pkgver=1.14.0
# _tag and _appimage are rewritten by precommit.sh from the actual GitHub release,
# because upstream tag/asset naming is inconsistent. Only bump _pkgver by hand.
_tag="v${_pkgver}"
_appimage="Bazecor-${_pkgver}-x64.AppImage"
# Same path Bazecor's own "Install udev rules" prompt writes to.
_udev_rules="/etc/udev/rules.d/60-dygma.rules"

pkgname="bazecor"
pkgver=${_pkgver/-/.}
pkgrel=1
pkgdesc="Graphical configurator for Dygma keyboards"
url="https://github.com/Dygmalab/Bazecor"
license=("GPL-3.0-only")
provides=("${pkgname}")
conflicts=("${pkgname}-git")
arch=("x86_64")
depends=('zlib' 'fuse2')
options=(!strip)
noextract=("${_appimage}")

# https://github.com/Dygmalab/Bazecor/releases/download/v1.4.0-rc4/Bazecor-1.4.0-rc.4-x64.AppImage
source=("${url}/releases/download/${_tag}/${_appimage}"
  "60-dygma.rules")
sha256sums=('87f7b1c19165fefdacc51945fe09af4002a897e122a14830b272961fd90fec37'
            'fb41ab779d29b04af7957dc773c3d516c70b7a2730e56b57163959e3d6b83245')

prepare() {
  # If the user let Bazecor install its udev rules, that file exists but no package
  # owns it, so pacman would refuse to install over it. Stop here and say why.
  if [[ -e $_udev_rules || -L $_udev_rules ]] && ! pacman -Qqo "$_udev_rules" &>/dev/null; then
    error "%s already exists and no package owns it." "$_udev_rules"
    plain "Bazecor's \"Install udev rules\" prompt created it. This package now installs that"
    plain "file itself, so pacman would refuse to install over it. Remove it, then update again:"
    plain ""
    plain "    sudo rm %s" "$_udev_rules"
    plain ""
    plain "The package installs the same rules, so nothing is lost unless you edited the file."
    return 1
  fi

  chmod +x "${_appimage}"
  "./${_appimage}" --appimage-extract
}

build() {
  # Adjust .desktop so it will work outside of AppImage container
  sed -i -E "s|Exec=AppRun|Exec=env DESKTOPINTEGRATION=false /usr/bin/${pkgname/b/B}|" \
    "squashfs-root/${pkgname/b/B}.desktop"
  # Fix permissions; .AppImage permissions are 700 for all directories
  chmod -R a-x+rX squashfs-root/usr
  # Do not use Capital B for exec
  sed -i "s/Exec=Bazecor/Exec=bazecor/" "squashfs-root/${pkgname/b/B}.desktop"
  # Use pkgdesc as the menu tooltip; drop any upstream Comment so there's only one
  sed -i -e "/^Comment=/d" -e "0,/^Name=/s|^Name=.*|&\nComment=${pkgdesc}|" \
    "squashfs-root/${pkgname/b/B}.desktop"

}

package() {
  install -Dm755 "${srcdir}/${_appimage}" "${pkgdir}/opt/${pkgname}/${_appimage}"

  # Desktop file for X
  install -Dm644 "${srcdir}/squashfs-root/${pkgname/b/B}.desktop" \
    "${pkgdir}/usr/share/applications/${pkgname}.desktop"

  # Desktop file for Wayland
  if [[ $XDG_SESSION_TYPE == "wayland" ]]; then
    electronFlags="--UseOzonePlatform --ozone-platform-hint=wayland %U"
    sed -i "s/%U/${electronFlags}/" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  fi

  # Icon images
  install -dm755 "${pkgdir}/usr/share/"
  cp -a "${srcdir}/squashfs-root/usr/share/icons" "${pkgdir}/usr/share/"

  # Symlink executable
  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/${_appimage}" "${pkgdir}/usr/bin/${pkgname}"

  # Udev rules. 60-dygma.rules must match `udevRulesToWrite` in
  # https://github.com/Dygmalab/Bazecor/blob/development/src/main/utils/udev.ts
  # exactly, comments included, or Bazecor asks to install them on every start.
  install -Dm644 "${srcdir}/60-dygma.rules" "${pkgdir}${_udev_rules}"
}
