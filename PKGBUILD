# Maintainer: duanluan <duanluan@outlook.com>
# 闭源且无源码，按 docs/aur-packaging-rules.md 第 1 节不加 -bin 后缀。
pkgname=palminput
pkgver=5.0.0.8540
pkgrel=1
pkgdesc='PalmInput Chinese input method (手心输入法) repackaged from the official Ubuntu deb'
arch=('x86_64')
url='https://xinshuru.com/'
license=('LicenseRef-Proprietary')
provides=("palminput-bin=${pkgver}")
conflicts=('palminput-bin')
depends=(
  'brotli'
  'bzip2'
  'cairo'
  'curl'
  'dbus'
  'desktop-file-utils'
  'fcitx5'
  'fontconfig'
  'freetype2'
  'gdk-pixbuf2'
  'glib2'
  'gtk3'
  'hicolor-icon-theme'
  'krb5'
  'libcurl-gnutls'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libpulse'
  'libstdc++'
  'libva'
  'libx11'
  'libxau'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libsoup3'
  'mesa'
  'openssl'
  'pango'
  'python'
  'shared-mime-info'
  'systemd-libs'
  'wayland'
  'webkit2gtk-4.1'
  'xcb-util'
  'xcb-util-cursor'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
  'zlib'
  'zstd'
)
options=('!strip' '!emptydirs')
source=("PalmInput-${pkgver}-ubuntu-22.04-amd64.deb::https://inputpc.qftcdn.com/installer/new/linux/PalmInput-${pkgver}-ubuntu-22.04-amd64.deb")
noextract=("PalmInput-${pkgver}-ubuntu-22.04-amd64.deb")
sha256sums=('009ce6a8c3e42e895de0af1322c1b6a0feb0d603b1fa5c029b8e0244f3a43a8e')

package() {
  bsdtar -xf "PalmInput-${pkgver}-ubuntu-22.04-amd64.deb" data.tar.xz
  bsdtar -xf data.tar.xz -C "${pkgdir}"

  # Debian ships the Fcitx5 addon and the GTK3 input module under the
  # multiarch directory; Arch loads them from the plain lib directories.
  install -Dm644 "${pkgdir}/usr/lib/x86_64-linux-gnu/fcitx5/libpalminput_ime.so" \
    "${pkgdir}/usr/lib/fcitx5/libpalminput_ime.so"
  install -Dm644 "${pkgdir}/usr/lib/x86_64-linux-gnu/gtk-3.0/3.0.0/immodules/im-palminput-gtk3.so" \
    "${pkgdir}/usr/lib/gtk-3.0/3.0.0/immodules/im-palminput-gtk3.so"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s /opt/palminput/PalmInputConfig "${pkgdir}/usr/bin/palminput"

  rm -rf "${pkgdir}/usr/lib/x86_64-linux-gnu"
}

post_install() {
  systemctl --global enable palminput.service palminput-host.service >/dev/null 2>&1 || true
  update-mime-database /usr/share/mime >/dev/null 2>&1 || true
  update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
  gtk-update-icon-cache -f -t /usr/share/icons/hicolor >/dev/null 2>&1 || true
  echo 'PalmInput 已安装；请在 Fcitx5 输入法配置中启用“手心输入法”。'
}

post_upgrade() {
  post_install
}

pre_remove() {
  systemctl --global disable palminput.service palminput-host.service >/dev/null 2>&1 || true
}

post_remove() {
  update-mime-database /usr/share/mime >/dev/null 2>&1 || true
  update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
  gtk-update-icon-cache -f -t /usr/share/icons/hicolor >/dev/null 2>&1 || true
}
