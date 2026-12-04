# Maintainer: Alexis Rossfelder <rossfelderalexis@gmail.com>
pkgname=pomme-rs-bin
pkgver=0.2.13
_mc=26.3
pkgrel=1
pkgdesc="PommeMC, a Minecraft client written in Rust and Vulkan from scratch (prebuilt binary)"
arch=('x86_64')
url="https://github.com/PommeMC/Client"
license=('GPL-3.0-or-later')
depends=('dbus' 'gcc-libs' 'glibc' 'systemd-libs' 'vulkan-icd-loader' 'openal' 'alsa-lib' 'libpulse')
provides=('pomme-client')
conflicts=('pomme-client' 'pomme-bin')
replaces=('pomme-bin')
options=('!strip' '!debug')
_gh="https://github.com/PommeMC/Client"
_tag="client-v$pkgver%2B$_mc"
source=("$pkgname-$pkgver.zip::$_gh/releases/download/$_tag/pomme-client-linux-x64-gnu.zip"
        "$pkgname-LICENSE-$pkgver::$_gh/raw/$_tag/LICENSE"
        "$pkgname-THIRD_PARTY_LICENSES-$pkgver.md::$_gh/raw/$_tag/THIRD_PARTY_LICENSES.md"
        "$pkgname-pomme-$pkgver.desktop::$_gh/raw/$_tag/packaging/linux/pomme.desktop"
        "$pkgname-icon-$pkgver.png::$_gh/raw/$_tag/pomme-client/assets/icon.png")
noextract=("$pkgname-$pkgver.zip")
sha256sums=('dc03e6d35d5e8135c82b25a5e02451e1070eea1d6aacb571790f738489e38970'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '2961293a1eae7ddf5c47a6511e83e424bffc94dd4121e079126793ec2b507fc6'
            '5bcfca9924d4c73f4e0e66ec55aee0c17e3968a9bc8765b34c3c4902df53dd4d'
            '7c8010042091bc8da6eb6872b22232571e50cc77c7282fa766d8e4b36b60fc61')

package() {
	install -d "$srcdir/bundle"
	bsdtar -xf "$srcdir/$pkgname-$pkgver.zip" -C "$srcdir/bundle"

	install -Dm755 "$srcdir/bundle/pomme-client" "$pkgdir/usr/bin/pomme-client"

	install -Dm644 "$srcdir/$pkgname-pomme-$pkgver.desktop" "$pkgdir/usr/share/applications/pomme.desktop"
	install -Dm644 "$srcdir/$pkgname-icon-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/pomme.png"

	install -Dm644 "$srcdir/$pkgname-LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$srcdir/$pkgname-THIRD_PARTY_LICENSES-$pkgver.md" \
		"$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
}
