# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：仅信任官方 GitHub release 资产，sha256 锁定官方 SHA256SUMS.txt。
pkgname=texturecraft-private-bin
pkgver=0.7.1
pkgrel=4
pkgdesc='自用维护：开源 clean-room 版 Adobe Substance Painter 替代（PBR 3D 纹理），上游 storytold/texturecraft'
arch=('x86_64')
url='https://getartcraft.com/apps/texturecraft'
license=('MIT' 'Apache')
provides=("texturecraft=$pkgver")
conflicts=('texturecraft' 'texturecraft-bin' 'texturecraft-git' 'ai.storyteller.texturecraft')
depends=('glibc' 'gcc-libs' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader')
optdepends=('alsa-lib: sound support'
            'pipewire-alsa: audio playback and recording via PipeWire'
            'pulseaudio: audio playback and recording via PulseAudio'
            'wayland: native Wayland display support'
            'libx11: X11 and XWayland display support'
            'libxcursor: X11 cursor handling'
            'libxi: X11 input handling'
            'libxrandr: X11 display resolution handling'
            'libglvnd: GPU rendering through EGL'
            'mesa: GPU rendering through EGL'
            'vulkan-driver: GPU rendering through Vulkan'
            'xdg-desktop-portal: native desktop integration and file dialogs'
            'cups: printing support')
source=("https://github.com/storytold/texturecraft/releases/download/v${pkgver}/texturecraft-${pkgver}-linux-x86_64.pkg.tar.zst")
sha256sums=('d5d879faba415b5ce47b1c2f169e55b6ba2d87c2fc420e474e1bb8005ab8f59b')

package() {
  bsdtar -xf "$srcdir/texturecraft-$pkgver-linux-x86_64.pkg.tar.zst" \
    -C "$pkgdir" --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.BUILDINFO'
}
