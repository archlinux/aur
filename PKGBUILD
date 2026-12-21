# SPDX-FileCopyrightText: 2026 Aditya Mehra <aix.m@outlook.com>
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Aditya Mehra <aix.m@outlook.com>
# Rift Home from its release's source (Arch, CachyOS, EndeavourOS, Manjaro). packaging/make-packages.sh builds the
# release's package with this file and a local source tarball.
pkgname=rift-home
pkgver=0.1.3
pkgrel=1
pkgdesc="A VR desktop for the Oculus Rift CV1 on RiftLinux: your apps, films and games in a room around you"
arch=('x86_64')
url="https://github.com/AIIX/RiftHome"
license=('Apache-2.0' 'CC-BY-4.0' 'BSL-1.0' 'CC0-1.0' 'LicenseRef-BlendKit-Royalty-Free')
depends=('riftlinux>=0.1.8' 'qt6-base' 'qt6-declarative' 'wlroots0.20' 'wayland' 'libxkbcommon' 'pixman' 'libdrm' 'openxr'
	'vulkan-icd-loader' 'libglvnd' 'polkit' 'glib2' 'dbus' 'xorg-xwayland' 'zlib' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja' 'wayland-protocols' 'vulkan-headers' 'shaderc' 'libxcb')
optdepends=('mpv: films in HDR and 3D on the cinema screen'
	'firefox: web browser with HDR video'
	'xdg-desktop-portal-gtk: file dialogs in the login session'
	'networkmanager: Network settings'
	'bluez-utils: Bluetooth settings'
	'libpulse: Sound settings (pactl)'
	'libnotify: messages from the desktop menu entry'
	'kde-cli-tools: keeps the desktop awake while Rift Home runs from the desktop'
	'steam: games, VR games and the udev rules game mode needs'
	'onnxruntime-cuda: 2D video in 3D on an NVIDIA card (TensorRT 11 works too)'
	'openvino: 2D video in 3D on an Intel Arc card')
# The release's own source tarball: its checksum is the one written here (GitHub's tag archive of the same tree has
# another, so a recipe pointing at it fails the check).
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('74887bb3b0a8630cd6f2fc28124b1dfede790f7e1ad6abaa58b6c4f536c071a9')

build() {
	cmake -S "RiftHome-$pkgver" -B build -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX=/usr
	cmake --build build
}

check() {
	QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 "RiftHome-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" "RiftHome-$pkgver/LICENSES/"*.txt
}
