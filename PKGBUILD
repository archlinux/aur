# Maintainer: 古方元水 <ye@archlinux>
# Contributor: 糯米狐 <nuomihu@archlinux>

pkgname=upmix-core-bin
pkgver=2.0.2
pkgrel=1
pkgdesc="Stereo to 5.1 upmixer: Electron GUI (liquid glass, Material You) + CLI/TUI, HTDemucs (prebuilt)"
arch=('x86_64')
url="https://github.com/gensui-fuga/upmix-core"
license=('MIT')
# 核心/旧 egui GUI 的依赖（readelf 实测）+ Electron 运行时依赖（照 electron44 的 depends）
depends=(
  'ffmpeg'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcb'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrender'
  'openssl'
  'wayland'
  'c-ares'
  'gtk3'
  'libevent'
  'libffi'
  'libpulse'
  'nss'
  'zlib'
  'fontconfig'
  'brotli'
  'libjpeg-turbo'
  'flac'
  'libdrm'
  'libxml2'
  'minizip'
  'opus'
  'libxslt'
  'harfbuzz'
  'freetype2'
  'alsa-lib'
  'libcups'
  'libnotify'
  'libsecret'
  'mesa'
  'pango'
  'cairo'
  'at-spi2-core'
  'systemd-libs'
  'xdg-utils'
  'libxcomposite'
  'libxdamage'
  'libxrandr'
  'libxfixes'
  'libxext'
  'libxtst'
  'libxss'
)
optdepends=('pipewire: WebRTC screen sharing under Wayland')
provides=('upmix-core' 'upmix-desktop')
conflicts=('upmix-core' 'upmix-desktop' 'upmix-desktop-bin')
options=('!strip')
source=(
  "upmix-core-linux-${CARCH}-v${pkgver}.tar.gz::https://github.com/gensui-fuga/upmix-core/releases/download/v${pkgver}/upmix-core-linux-x86_64.tar.gz"
  "upmix-desktop-linux-${CARCH}-v${pkgver}.tar.gz::https://github.com/gensui-fuga/upmix-core/releases/download/v${pkgver}/upmix-desktop-linux-x64.tar.gz"
  "LICENSE::https://raw.githubusercontent.com/gensui-fuga/upmix-core/v${pkgver}/LICENSE"
)
sha256sums=(
  'd3b4b6f3585eb878fb897b4f7574447763387db8763ba9b53b180813059ce638'
  '2eeb2869aef524016269509dcc2a3f0900a32a56136c116f2418557f2fc43a92'
  '55aadbacf89b539c4f086c608a0f21129a0ce0c09285447e2eb356d37017bf0d'
)

package() {
  # CLI / TUI / legacy egui GUI 放 /usr/lib/upmix-core（与 models 同目录）
  install -d "$pkgdir/usr/lib/upmix-core"
  install -m755 upmix-core upmix-tui "$pkgdir/usr/lib/upmix-core/"
  install -m755 upmix-gui-legacy "$pkgdir/usr/lib/upmix-core/upmix-gui-legacy"
  cp -a models "$pkgdir/usr/lib/upmix-core/"

  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/upmix-core/upmix-core "$pkgdir/usr/bin/upmix-core"
  ln -s /usr/lib/upmix-core/upmix-tui "$pkgdir/usr/bin/upmix-tui"
  ln -s /usr/lib/upmix-core/upmix-gui-legacy "$pkgdir/usr/bin/upmix-gui-legacy"

  # Electron 2.x 新界面：装到 /opt/upmix-desktop；upmix-gui 和 upmix-desktop 都指向它
  install -d "$pkgdir/opt/upmix-desktop"
  cp -a Upmix-linux-x64/. "$pkgdir/opt/upmix-desktop/"
  # tar 里 Upmix-linux-x64 目录权限是 700，cp -a 会把 dest 也设成 700（普通用户进不去）
  chmod 755 "$pkgdir/opt/upmix-desktop"
  chmod -R a+rX "$pkgdir/opt/upmix-desktop"
  chmod 755 "$pkgdir/opt/upmix-desktop/Upmix"
  ln -s /opt/upmix-desktop/Upmix "$pkgdir/usr/bin/upmix-gui"
  ln -s /opt/upmix-desktop/Upmix "$pkgdir/usr/bin/upmix-desktop"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"

  install -d "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/upmix-core.desktop" << 'EOF'
[Desktop Entry]
Type=Application
Name=Upmix
Name[zh_CN]=Upmix 声道上混
Comment=Stereo to 5.1 upmixer with HTDemucs neural source separation
Comment[zh_CN]=立体声转 5.1 声道，支持 HTDemucs 神经网络源分离
Exec=upmix-gui
Icon=upmix-core
Terminal=false
Categories=AudioVideo;Audio;AudioVideoEditing;
Keywords=audio;5.1;surround;upmix;demucs;stereo;
StartupWMClass=Upmix Desktop
EOF

  install -d "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  cat > "$pkgdir/usr/share/icons/hicolor/scalable/apps/upmix-core.svg" << 'EOF'
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <rect width="512" height="512" rx="112" fill="#f5f0e6"/>
  <g fill="#8a8578">
    <circle cx="256" cy="98" r="25"/>
    <circle cx="120" cy="166" r="21"/>
    <circle cx="392" cy="166" r="21"/>
    <circle cx="120" cy="340" r="21"/>
    <circle cx="392" cy="340" r="21"/>
  </g>
  <circle cx="256" cy="424" r="30" fill="#b9a88f"/>
  <circle cx="256" cy="262" r="104" fill="none" stroke="#3a3733" stroke-width="10" opacity="0.30"/>
  <circle cx="256" cy="262" r="62" fill="#3a3733"/>
</svg>
EOF
}
