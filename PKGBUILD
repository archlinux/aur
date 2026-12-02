# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=artcraft-bin
_pkgname=artcraft
_upstream_url=https://github.com/storytold/artcraft
_distname=artcraft
_tag_prefix=artcraft-v
pkgver=0.41.1
pkgrel=1
pkgdesc="ArtCraft Studio: IDE for interactive AI image and video creation (prebuilt binary)"
arch=('x86_64' 'aarch64')
url=https://github.com/storytold/artcraft
license=('Apache-2.0' 'MIT')
depends=('glibc' 'gcc-libs' 'hicolor-icon-theme' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'webkit2gtk-4.1' 'gtk3' 'openssl')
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
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip')
source_x86_64=("$_distname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$_tag_prefix$pkgver/$_distname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_distname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/$_tag_prefix$pkgver/$_distname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('149f9748ea33553177c021e1ade47a195fad25b881129d4178fe5bd922a94eb4')
sha256sums_aarch64=('cb780e02e87234927d339c87dee03b224e1641320758be813d31d442d9a691ae')

package() {
	local _root="$srcdir/$_distname-$pkgver-linux-$CARCH"
	install -Dm755 "$_root/bin/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
	cp -a "$_root/share" "$pkgdir/usr/share"
}
