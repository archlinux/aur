# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=aurora-rc-bin
pkgver=1.0.0_rc7_test.185
pkgrel=1
pkgdesc="Lightweight native Steam desktop client written in Rust (no Chromium/steamwebhelper)"
url="https://github.com/mollie2999/Aurora"
arch=("x86_64")
depends=("glibc" "gcc-libs" "dbus" "openssl-3" "systemd-libs" "libglvnd" "libxkbcommon" "libxkbcommon-x11" "libx11" "libxcursor" "libxi" "libxrandr" "wayland")
optdepends=("steam: Proton, and the windowless Steam host for Steam-DRM, native and anti-cheat games" "ffmpeg: store trailers" "libpulse: store trailer sound")
provides=("aurora")
conflicts=("aurora" "aurora-bin")
options=("!strip" "!debug")
license=("MIT")

source=("Aurora-Linux-x86_64-${pkgver}.tar.gz::https://github.com/mollie2999/Aurora/releases/download/v${pkgver//_/-}/Aurora-Linux-x86_64.tar.gz")
sha256sums=('5b64cccb43d62d8921e6a5c0011283ed116c2181a1e832e39189fb7bfb819cd3')

package() {
  cd "${srcdir}/Aurora-Linux-x86_64"
  
  # steamhost, libVkLayer_aurora_overlay.so and the steamclient DLLs must sit beside
  # aurora (it looks for them next to its own executable, symlinks resolved).
  install -Dm755 aurora "${pkgdir}/opt/aurora/aurora"
  install -Dm755 steamhost "${pkgdir}/opt/aurora/steamhost"
  install -Dm755 libVkLayer_aurora_overlay.so "${pkgdir}/opt/aurora/libVkLayer_aurora_overlay.so"
  install -Dm755 libaurora_htmlsurface.so "${pkgdir}/opt/aurora/libaurora_htmlsurface.so"
  install -Dm755 aurora-html-helper "${pkgdir}/opt/aurora/aurora-html-helper"
  if [ -f libSDL3.so.0 ]; then
    install -Dm755 libSDL3.so.0 "${pkgdir}/opt/aurora/libSDL3.so.0"
  fi
  if [ -f SDL3-LICENSE.txt ]; then
    install -Dm644 SDL3-LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/SDL3-LICENSE.txt"
  fi
  local dll
  for dll in steamclient64.dll steamclient32.dll; do
    if [ -f "${dll}" ]; then install -Dm644 "${dll}" "${pkgdir}/opt/aurora/${dll}"; fi
  done
  install -d "${pkgdir}/usr/bin"
  ln -s /opt/aurora/aurora "${pkgdir}/usr/bin/aurora"
  
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  if [ -f icon-256.png ]; then
    install -Dm644 icon-256.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/aurora.png"
  fi
  printf '%s\n' \
    '[Desktop Entry]' \
    'Type=Application' \
    'Name=Aurora' \
    'GenericName=Steam client' \
    'Comment=Unofficial Steam client written in Rust' \
    'Exec=aurora' \
    'Icon=aurora' \
    'Terminal=false' \
    'Categories=Game;' \
    'StartupWMClass=SteamInRust' \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/aurora.desktop"
}

