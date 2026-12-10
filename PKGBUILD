# Maintainer: minpeter <minpeter@users.noreply.github.com>
# Contributor: minpeter <kali2005611@gmail.com>
# Repository: https://github.com/minpeter/aur-epic-games-launcher-bin

pkgname=epic-games-launcher-bin
pkgver=0.133.0
_commit=g3dfbc8d
pkgrel=1
pkgdesc="Official Epic Games Store launcher (Preview)"
arch=('x86_64')
url="https://launcher.epicgames.com/"
license=('LicenseRef-EpicGamesLauncher')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gst-plugins-good'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libsoup3'
  'libx11'
  'webkit2gtk-4.1'
)
optdepends=(
  'libsecret: store authentication tokens in the system keyring'
  'xdg-utils: open external links in the default browser'
)
provides=("epic-games-launcher=${pkgver}")
conflicts=('epic-games-launcher')
options=('!debug' '!strip')

_deb="EpicGamesLauncher-${pkgver}-${_commit}-x86_64.deb"
source=("${_deb}::https://content-download-egs.distro.on.epicgames.com/Builds/EGLv2/${pkgver}%2B${_commit}/Linux/EpicGamesLauncher-x86_64.deb")
noextract=("${_deb}")
sha256sums=('b07417b49edc3eec15b3390bb512a036672f334eed7f4d3bcbcfb24945c35dfa')

prepare() {
  rm -rf "${srcdir}/deb"
  mkdir -p "${srcdir}/deb/data"
  bsdtar -xf "${srcdir}/${_deb}" -C "${srcdir}/deb"
  bsdtar -xf "${srcdir}"/deb/data.tar.* -C "${srcdir}/deb/data"
}

package() {
  cd "${srcdir}/deb/data"

  install -Dm755 usr/bin/EpicGamesLauncher \
    "${pkgdir}/usr/lib/epic-games-launcher/bin/EpicGamesLauncher"
  install -Dm755 usr/lib/epic-games-launcher/libEOSSDK-Linux-Shipping.so \
    "${pkgdir}/usr/lib/epic-games-launcher/libEOSSDK-Linux-Shipping.so"
  install -Dm644 usr/lib/epic-games-launcher/resources/ThirdPartyNotices.txt \
    "${pkgdir}/usr/lib/epic-games-launcher/resources/ThirdPartyNotices.txt"
  # RUNPATH $ORIGIN/../lib/epic-games-launcher resolves to the package root.
  install -dm755 "${pkgdir}/usr/lib/epic-games-launcher/lib"
  ln -s .. "${pkgdir}/usr/lib/epic-games-launcher/lib/epic-games-launcher"

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/EpicGamesLauncher" <<'EOF'
#!/bin/sh
export EGL_DISABLE_SELF_UPDATE="${EGL_DISABLE_SELF_UPDATE:-1}"
exec /usr/lib/epic-games-launcher/bin/EpicGamesLauncher "$@"
EOF
  ln -s EpicGamesLauncher "${pkgdir}/usr/bin/epic-games-launcher"

  install -Dm644 usr/share/applications/epic-games-launcher.desktop \
    "${pkgdir}/usr/share/applications/epic-games-launcher.desktop"

  local icons=(usr/share/icons/hicolor/*/apps/EpicGamesLauncher.*)
  if (( ${#icons[@]} == 0 )) || [[ ! -f "${icons[0]}" ]]; then
    echo "No EpicGamesLauncher hicolor icons found in deb" >&2
    return 1
  fi
  local icon
  for icon in "${icons[@]}"; do
    install -Dm644 "${icon}" "${pkgdir}/${icon}"
  done

  install -Dm644 usr/lib/epic-games-launcher/resources/ThirdPartyNotices.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/ThirdPartyNotices.txt"
}
