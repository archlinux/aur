# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=misterdownloadmanager-bin
_pkgname=misterdownloadmanager
_upstream_url=https://github.com/anefzaoui/misterdownloadmanager
_distname=MisterDownloadManager
pkgver=0.6.1
pkgrel=1
pkgdesc="The ultimate open-source download manager (prebuilt binary)"
arch=('x86_64')
url="https://github.com/anefzaoui/$_pkgname"
license=('GPL-3.0-only')
depends=('dbus' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd'
         'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11'
         'libxrender' 'wayland')
optdepends=('flatpak: install browser extensions'
            'vulkan-icd-loader: GPU-accelerated rendering')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip')
source=("misterdownloadmanager.png")
sha256sums=('fc59e4d4bff9763fe526f418e5d9230d15e2d42fb368869b7163e4d8a2720f1b')
source_x86_64=("$_distname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/$_distname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('b2b35b757d575698e91cba8f940cd8004ef84616f9d55d6b4896d8fc8c49d5e0')

package() {
	local _root="$srcdir/$_distname-$pkgver-linux-x86_64"
	install -Dm755 "$_root/misterdownloadmanager" "$pkgdir/usr/bin/misterdownloadmanager"
	install -Dm755 "$_root/misterdownloadmanager-cli" "$pkgdir/usr/bin/misterdownloadmanager-cli"
	install -Dm755 "$_root/misterdownloadmanager-mcp" "$pkgdir/usr/bin/misterdownloadmanager-mcp"
	install -Dm755 "$_root/misterdownloadmanager-nmhost" "$pkgdir/usr/bin/misterdownloadmanager-nmhost"
	install -Dm644 "$srcdir/misterdownloadmanager.png" "$pkgdir/usr/share/icons/hicolor/64x64/apps/misterdownloadmanager.png"
	# Upstream ships no .desktop entry; provide a minimal one so the app
	# shows up in application menus.
	install -d "$pkgdir/usr/share/applications"
	cat > "$pkgdir/usr/share/applications/misterdownloadmanager.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Mister Download Manager
GenericName=Download Manager
Comment=Download and manage files
Exec=misterdownloadmanager %U
Icon=misterdownloadmanager
Terminal=false
Categories=Network;FileTransfer;
StartupNotify=true
StartupWMClass=misterdownloadmanager
DESKTOP
	install -d "$pkgdir/usr/share/misterdownloadmanager"
	install -Dm644 "$_root/ATTRIBUTION.md" "$pkgdir/usr/share/doc/$pkgname/ATTRIBUTION.md"
	install -Dm644 "$_root/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	# Browser extensions
	install -d "$pkgdir/usr/share/misterdownloadmanager/extension-chromium"
	cp -a "$_root/extension-chromium/." "$pkgdir/usr/share/misterdownloadmanager/extension-chromium/"
	install -Dm644 "$_root/mdm-firefox.xpi" "$pkgdir/usr/share/misterdownloadmanager/mdm-firefox.xpi"
}
