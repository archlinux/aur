# Maintainer: Piyush <piyushxcoder@gmail.com>

pkgname=notion-desktop-bin
pkgver=7.46.0
pkgrel=1
pkgdesc="Notion Desktop, the official Linux app (repackaged from Notion's Flatpak repository)"
arch=('x86_64' 'aarch64')
url="https://app.linux-packages.notion.com/"
license=('LicenseRef-Notion')
depends=('alsa-lib' 'at-spi2-core' 'gtk3' 'libdrm' 'libnotify' 'libpipewire'
         'libsecret' 'libxkbcommon' 'libxss' 'libxtst' 'mesa' 'nss' 'xdg-utils')
makedepends=('ostree')
optdepends=('libappindicator-gtk3: system tray icon on some desktops'
            'org.freedesktop.secrets: store login credentials in the keyring')
provides=('notion-desktop')
conflicts=('notion-desktop')
options=('!strip' '!debug')

# OSTree remote published by Notion (see notion.flatpakref).
_remote="https://app.linux-packages.notion.com/"
_appid="com.notion.app.desktop.notion"
# Commits are pinned per architecture and verified against Notion's GPG key.
# Update with: ostree remote summary --repo=<repo> notion
_commit_x86_64=e8938720852f12f2a007ca686914207dfc4cbf274bbdf1031c23155ca036841b
_commit_aarch64=80de744d82927945fa7fa34feb9faeda1c50124656c5dea7ce12c56445917656

source=('notion.gpg'
        'notion-desktop.sh'
        'notion-desktop.desktop')
sha256sums=('51cb713c3bdbc47d4798fde0820ab61b669a6fac14bd24bc3f27414683ef053f'
            'cbeb5d0a7c84b90c1ec58dccf6e4aabff50f46ee2eef15b478375e3a7bbb60ba'
            'c600b322328575ec67cf81d55fb7936ab2ca611897431b7e59a32c2f83718bcc')

prepare() {
  local _commit="_commit_${CARCH}"
  local _ref="app/${_appid}/${CARCH}/stable"

  rm -rf repo app
  ostree init --repo=repo --mode=bare-user-only
  ostree remote add --repo=repo --gpg-import="${srcdir}/notion.gpg" \
    notion "${_remote}"
  ostree pull --repo=repo notion "${_ref}@${!_commit}"
  ostree checkout --repo=repo -U "${!_commit}" app

  # Commit subject reads "... dist/linux-<arch>/Notion-<version>.flatpak ..."
  local _ver
  _ver=$(ostree log --repo=repo "${!_commit}" | grep -m1 -oP 'Notion-\K[0-9.]+(?=\.flatpak)')
  if [[ ${_ver} != "${pkgver}" ]]; then
    error "Pinned commit is Notion ${_ver:-<unknown>}, but pkgver is ${pkgver}"
    return 1
  fi
}

package() {
  local _files="${srcdir}/app/files"

  install -dm755 "${pkgdir}/opt"
  cp -a "${_files}/lib/${_appid}" "${pkgdir}/opt/notion-desktop"
  chmod 4755 "${pkgdir}/opt/notion-desktop/chrome-sandbox"

  install -Dm755 "${srcdir}/notion-desktop.sh" "${pkgdir}/usr/bin/notion-desktop"
  install -Dm644 "${srcdir}/notion-desktop.desktop" \
    "${pkgdir}/usr/share/applications/notion-desktop.desktop"

  local _icon _size
  for _icon in "${_files}"/share/icons/hicolor/*/apps/"${_appid}".png; do
    _size=$(basename "$(dirname "$(dirname "${_icon}")")")
    install -Dm644 "${_icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/notion-desktop.png"
  done

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /opt/notion-desktop/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron"
  ln -s /opt/notion-desktop/LICENSES.chromium.html \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
