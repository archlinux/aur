# Maintainer: nezu <nezu@nezu.cc>
pkgname=teamwork-desktop
pkgver=1.4.2
pkgrel=1
pkgdesc="Teamwork for Desktop - Launch Teamwork directly from your desktop."
arch=('any')
url="https://integrations.teamwork.com/integrations/teamwork-projects-desktop/"
license=('unknown')
depends=(electron39)
makedepends=(asar 7zip)
source=(
	# latest release can be found here: https://tw-open.s3.amazonaws.com/projects/electron/releases/latest.yml
	"$pkgname-$pkgver.exe::https://tw-open.s3.amazonaws.com/projects/electron/releases/teamwork-projects-desktop_$pkgver.exe"
	"fix-titlebar.patch"
	"remove-auto-update.patch"
	"teamwork-desktop.desktop"
	"teamwork-desktop.sh")
noextract=("$pkgname-$pkgver.exe")
sha256sums=('a41a529c4741b8fa01d932d53d160889651986c121f19e00ec80e812ba76c6db'
            'e0c69e7a9d26d4afe1389a0348e34d84affa6783b0f64b4a6c9752041e8d0595'
            '57071e5305fe9b973b8d48e90e827a9323f3f0b5b15f3ba5ecb4e57e03b1cc8f'
            'abd0bf317ac70d5aa51516508cdcf09875496b8bfde643af52df98f0e58d0b93'
            '84e78e25f8fbf6aa94a44c5aa1dd905f288daa85eeab1d956aaeed242fa94836')

prepare() {
	7z e -y "$pkgname-$pkgver.exe" '$PLUGINSDIR/app-64.7z' >/dev/null
	7z x -y app-64.7z resources/app.asar >/dev/null
	cd resources
	asar extract app.asar app
	patch --directory="app" --forward --strip=1 --input="${srcdir}/remove-auto-update.patch"
	patch --directory="app" --forward --strip=1 --input="${srcdir}/fix-titlebar.patch"
}

build() {
	cd resources
	asar pack app patched-app.asar
}

package() {
	install -Dm644 resources/patched-app.asar "$pkgdir/usr/lib/$pkgname/resources/app.asar"
	install -Dm755 "$pkgname.sh" "$pkgdir/usr/bin/$pkgname"
	install -Dm644 "$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
	install -Dm644 resources/app/src/renderer/images/logo.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
}
