pkgname=privli-bin
pkgver=4.1.0
pkgrel=1
pkgdesc='Private AirDrop-style file and clipboard sharing with iPhone, Android, Mac and Windows (Quick Share compatible)'
arch=('x86_64')
url='https://nearby.local1st.app'
license=('custom')
options=('!debug' '!strip')
depends=('gtk3' 'glib2' 'wayland' 'curl' 'systemd-libs' 'sdbus-cpp')
optdepends=(
  'avahi: find devices on the local network (enable avahi-daemon)'
  'bluez: find devices over Bluetooth'
  'xdg-desktop-portal: share the keyboard and mouse on GNOME and KDE, stay awake during a transfer'
  'fuse3: drag files here from another device'
  'xdg-user-dirs: save to your own download folder'
  'wl-clipboard: sync the clipboard while the window is hidden'
  'nautilus-python: Send with Privli in the Files context menu'
  'libva: second screens, with the graphics card'
  'vulkan-icd-loader: show another desktop, with the graphics card'
  'ffmpeg: show another desktop without a decoder in the graphics card'
  'usbmuxd: share the keyboard and mouse with an iPhone or iPad over USB'
)
source=(
  'Privli-4.1.0-linux-x86_64.tar.gz::https://github.com/Local1stDotApp/paste_share_open_source/releases/download/latest/Privli-4.1.0-linux-x86_64.tar.gz'
  'LICENSE.privli'
)
sha256sums=(
  'd4bdd5aeb92a96c746553d008eb2277aeddb16a441d2ef2cbf7544bab1e78ee2'
  'SKIP'
)

package() {
  local bundle_dir="${srcdir}/bundle"

  rm -rf "${bundle_dir}"
  mkdir -p "${bundle_dir}"
  bsdtar -xpf "${srcdir}/Privli-4.1.0-linux-x86_64.tar.gz" -C "${bundle_dir}"

  install -dm755 "${pkgdir}/opt/privli"
  cp -a "${bundle_dir}/." "${pkgdir}/opt/privli/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s /opt/privli/nearby "${pkgdir}/usr/bin/privli"

  install -dm755 "${pkgdir}/usr/share/applications"
  sed     -e 's|__EXEC_PATH__|/usr/bin/privli|g'     -e 's|__ICON_PATH__|privli|g'     "${bundle_dir}/app.local1st.nearby.desktop" > "${pkgdir}/usr/share/applications/privli.desktop"

  install -Dm644 "${bundle_dir}/resources/app_icon.png"     "${pkgdir}/usr/share/icons/hicolor/512x512/apps/privli.png"
  install -Dm644 "${srcdir}/LICENSE.privli"     "${pkgdir}/usr/share/licenses/privli/LICENSE"
  if [[ -f "${bundle_dir}/LICENSES.txt" ]]; then
    install -Dm644 "${bundle_dir}/LICENSES.txt"       "${pkgdir}/usr/share/licenses/privli/THIRD_PARTY"
  fi
  # "Send with Privli" in Files; inert unless nautilus-python is installed.
  if [[ -f "${bundle_dir}/integration/nautilus/privli.py" ]]; then
    install -Dm644 "${bundle_dir}/integration/nautilus/privli.py"       "${pkgdir}/usr/share/nautilus-python/extensions/privli.py"
  fi
  # Share > Privli in Folio (Omarchy's file manager).
  if [[ -d "${bundle_dir}/integration/folio/privli" ]]; then
    install -Dm644 "${bundle_dir}/integration/folio/privli/manifest.json"       "${pkgdir}/usr/share/folio/plugins/privli/manifest.json"
    install -Dm755 "${bundle_dir}/integration/folio/privli/privli-folio"       "${pkgdir}/usr/share/folio/plugins/privli/privli-folio"
  fi
  # "Send with Privli…" in Dolphin.
  if [[ -f "${bundle_dir}/integration/dolphin/privli.desktop" ]]; then
    install -dm755 "${pkgdir}/usr/share/kio/servicemenus"
    sed       -e 's|__EXEC_PATH__|/usr/bin/privli|g'       -e 's|__ICON_PATH__|privli|g'       "${bundle_dir}/integration/dolphin/privli.desktop" > "${pkgdir}/usr/share/kio/servicemenus/privli.desktop"
  fi
  # The keyboard and mouse of an Android phone on a USB cable.
  if [[ -f "${bundle_dir}/integration/udev/71-privli-phones.rules" ]]; then
    install -Dm644 "${bundle_dir}/integration/udev/71-privli-phones.rules"       "${pkgdir}/usr/lib/udev/rules.d/71-privli-phones.rules"
  fi
}
