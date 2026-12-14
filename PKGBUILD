# Maintainer: quantulr <35954003+quantulr@users.noreply.github.com>

pkgname=gocut-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Fast, local-first native video editor for creators'
arch=('x86_64' 'aarch64')
url='https://gocut.app'
# 上游未发布许可证文本（mygo 构建系统将其标记为 LicenseRef-custom）。
license=('LicenseRef-custom')
depends=('gcc-libs'
         'glibc'
         'gst-libav'
         'gst-plugins-bad'
         'gst-plugins-base'
         'gst-plugins-base-libs'
         'gst-plugins-good'
         'gstreamer'
         'gtk4>=1:4.14'
         'vulkan-icd-loader')
optdepends=('gst-plugins-ugly: x264/x265 encoder support for MP4 export'
            'libsecret: store secrets in the system keyring'
            'libayatana-appindicator: tray icon support'
            'gtk4-layer-shell: layer-shell panels and overlays on Wayland')
provides=("gocut=$pkgver")
conflicts=('gocut')
options=('!strip' '!debug')
# Debian 包与上游 tar.gz 内的二进制完全相同，且已按官方 Linux 布局排好。
source_x86_64=("gocut-${pkgver}-amd64.deb::https://github.com/egoist/gocut-support/releases/download/v${pkgver}/gocut_${pkgver}_amd64.deb")
source_aarch64=("gocut-${pkgver}-arm64.deb::https://github.com/egoist/gocut-support/releases/download/v${pkgver}/gocut_${pkgver}_arm64.deb")
sha256sums_x86_64=('4004ca4ca381ebdf16fbf209e7ac584c1c4e33bda239fdc984bc7c082b2fd360')
sha256sums_aarch64=('ae2ff68e3c77814cabfde08383ad301c9c1c78197e123da1766a836e39ebc1e2')

package() {
	cd "$srcdir"

	local deb
	case "$CARCH" in
		x86_64) deb="gocut-${pkgver}-amd64.deb" ;;
		aarch64) deb="gocut-${pkgver}-arm64.deb" ;;
	esac

	# deb 的 data.tar 已包含官方布局：应用及 .so、audio、skills 在 /opt/gocut，
	# /usr/bin/gocut 为符号链接，desktop 条目指向 /opt/gocut/gocut，
	# 另有 hicolor 主题的 256x256 与 512x512 图标。
	# bsdtar 会自动识别 data.tar 的压缩格式。
	bsdtar -xOf "$deb" "$(bsdtar -tf "$deb" | grep '^data\.tar')" |
		bsdtar -xf - -C "$pkgdir"
}