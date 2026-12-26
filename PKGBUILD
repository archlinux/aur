# Maintainer: 古方元水 <ye@archlinux>
# Upmix 2.0 Electron desktop GUI (prebuilt). Bundles its own upmix-core/ffmpeg/models
# under resources/bin, so it doesn't depend on the upmix-core-bin package.

pkgname=upmix-desktop-bin
pkgver=2.0.1
pkgrel=3
pkgdesc="Stereo to 5.1 upmixer: Electron + Chromium GUI with liquid/frosted glass, Material You, Monet (prebuilt)"
arch=('x86_64')
url="https://github.com/gensui-fuga/upmix-core"
license=('MIT')
depends=(
  'c-ares' 'glibc' 'gcc-libs' 'gtk3' 'libevent' 'libffi' 'libpulse' 'nss' 'zlib'
  'fontconfig' 'brotli' 'libjpeg-turbo' 'flac' 'libdrm' 'libxml2' 'minizip' 'opus'
  'libxslt' 'harfbuzz' 'freetype2' 'alsa-lib' 'libcups' 'libnotify' 'libsecret'
  'mesa' 'libxkbcommon' 'pango' 'cairo' 'at-spi2-core' 'systemd-libs' 'xdg-utils'
  'hicolor-icon-theme' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxrandr'
  'libxfixes' 'libxext' 'libxi' 'libxtst' 'libxss' 'libxrender'
)
optdepends=('pipewire: WebRTC screen sharing under Wayland')
provides=('upmix-desktop')
conflicts=('upmix-desktop' 'upmix-core-bin')
options=('!strip')
source=(
  "upmix-desktop-${CARCH}-v${pkgver}.tar.gz::https://github.com/gensui-fuga/upmix-core/releases/download/v${pkgver}/upmix-desktop-linux-x64.tar.gz"
  "LICENSE::https://raw.githubusercontent.com/gensui-fuga/upmix-core/v${pkgver}/LICENSE"
)
sha256sums=(
  '05065c2e3cd0340753c3dafe345055e290cee010796b7dddfe163e0bac668bdb'
  '55aadbacf89b539c4f086c608a0f21129a0ce0c09285447e2eb356d37017bf0d'
)

package() {
  # 整个 Electron 应用放到 /opt/upmix-desktop（Upmix 可执行 + resources/bin/{upmix-core,ffmpeg,models}）
  install -d "$pkgdir/opt/upmix-desktop"
  cp -a Upmix-linux-x64/. "$pkgdir/opt/upmix-desktop/"
  # tar 里目录权限是 700，cp -a 会把 dest 也设成 700（普通用户进不去）
  chmod 755 "$pkgdir/opt/upmix-desktop"
  chmod -R a+rX "$pkgdir/opt/upmix-desktop"
  chmod 755 "$pkgdir/opt/upmix-desktop/Upmix"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/upmix-desktop/Upmix "$pkgdir/usr/bin/upmix-desktop"

  install -d "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/upmix-desktop.desktop" << 'EOF'
[Desktop Entry]
Type=Application
Name=Upmix
Name[zh_CN]=Upmix 声道上混
Comment=Stereo to 5.1 upmixer (Electron GUI)
Comment[zh_CN]=立体声转 5.1 声道（Electron 新界面）
Exec=upmix-desktop
Icon=audio-x-generic
Terminal=false
Categories=AudioVideo;Audio;AudioVideoEditing;
Keywords=audio;5.1;surround;upmix;demucs;stereo;
EOF

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
