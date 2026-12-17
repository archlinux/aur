# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=uscreen-bin
_pkgname=uscreen
_upstream_url=https://github.com/majmichu1/UScreen
_distname=uscreen
_sums_file=SHA256SUMS
pkgver=1.2.20
pkgrel=1
pkgdesc="Use an Android tablet as a USB second display and graphics tablet (prebuilt binary)"
arch=('x86_64')
url="https://github.com/majmichu1/UScreen"
license=('MIT' 'LGPL-2.1-or-later')
depends=('android-tools' 'evdi-dkms' 'ffmpeg' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
optdepends=('libkscreen: automatic display placement on KDE Plasma'
            'hyprland: automatic display placement on Hyprland'
            'xorg-xrandr: display placement on X11')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip')
install=uscreen.install
source=("LICENSE" "THIRD_PARTY_LICENSES.md" "uscreen.install")
sha256sums=('a56b3410502afc790faa75e4d430147bd35a3dda330129efd9ac4a798c6d308c'
            'b89ee6d19024a833f48d8d156d898e0ff21e1da1c20c81e5a06449e4fe2a4bcb'
            'c4161ce032b2bd02eb4bd19132b0c5ea1502fd96a426ba40d4c6bed6d515f2e0')
source_x86_64=("$_distname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_distname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('ec52f16b0f9f5b19de2e35904763577122ae40dd69b007a525069f66b933cdd1')

package() {
	local _root="$srcdir/$_distname-$pkgver"
	install -Dm755 "$_root/bin/uscreen" "$pkgdir/usr/bin/uscreen"
	install -Dm755 "$_root/bin/uscreen-gui" "$pkgdir/usr/bin/uscreen-gui"
	# The helper finds libevdi through its $ORIGIN rpath; both must live in
	# the same directory. uscreen auto-detects /usr/lib/uscreen/evdi_helper.
	install -Dm755 "$_root/bin/evdi_helper" "$pkgdir/usr/lib/uscreen/evdi_helper"
	install -Dm755 "$_root/bin/libevdi.so.1.15.0" "$pkgdir/usr/lib/uscreen/libevdi.so.1.15.0"
	ln -sf libevdi.so.1.15.0 "$pkgdir/usr/lib/uscreen/libevdi.so.1"
	install -Dm644 "$_root/scripts/uscreen.desktop" "$pkgdir/usr/share/applications/uscreen.desktop"
	install -Dm644 "$_root/packaging/icons/uscreen.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/uscreen.svg"
	install -Dm644 "$_root/packaging/icons/uscreen-pen.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/uscreen-pen.svg"
	install -Dm644 "$_root/packaging/uscreen.service" "$pkgdir/usr/lib/systemd/user/uscreen.service"
	install -Dm644 "$_root/packaging/uscreen-evdi.conf" "$pkgdir/usr/lib/modprobe.d/uscreen-evdi.conf"
	install -Dm644 "$_root/packaging/uscreen-modules.conf" "$pkgdir/usr/lib/modules-load.d/uscreen.conf"
	install -Dm644 "$_root/packaging/60-uscreen-uinput.rules" "$pkgdir/usr/lib/udev/rules.d/60-uscreen-uinput.rules"
	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$srcdir/THIRD_PARTY_LICENSES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
}
