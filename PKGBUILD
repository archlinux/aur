# Maintainer: Drake Strickland <drake.o.strickland at gmail dot com>

pkgname=mariokart64recompiled-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="A static recompilation of Mario Kart 64"
arch=("x86_64" "aarch64")
_reponame=MarioKart64Recomp
url="https://github.com/sonicdcer/${_reponame}"
_raw_url="https://raw.githubusercontent.com/sonicdcer/${_reponame}/refs/tags/${pkgver}"
license=('GPL-3.0-only')
depends=(
	"freetype2"
	"gtk3"
	"libatomic"
	"libice"
	"sdl2"
)

source_x86_64=(${url}/releases/download/${pkgver}/MarioKart64Recompiled-Linux-X64-Release.zip)
sha256sums_x86_64=('f797491440d49673b2ee3b4eac87f3a496ea08df05affe5f1df9065150eaf959')

source_aarch64=(${url}/releases/download/${pkgver}/MarioKart64Recompiled-Linux-ARM64-Release.zip)
sha256sums_aarch64=('947915f43f457a9ece05fd2c0fc21394a4b41c46c44ae8dc66dc1d077648e6a6')

source=(
    "${_raw_url}/icons/512.png"
    "${_raw_url}/COPYING"
    "MarioKart64Recompiled-bin.desktop"
    "mariokart64recompiled" # A wrapper script
    )
sha256sums=('db4c60f333142d48d29d33f2c60739380d2ac104e24024c11f63d01aff239710'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '0177222d56eb20101243bc6dd87f6afc1bd4c4ea455f50c0202e36b904cb3838'
            '4b52d9b547822e0904882a12a7453adb7b5633f59c06f6b10239e9ea4b951dff')

prepare() {
	# This is needed because the initial download is a .zip
	bsdtar -xf MarioKart64Recompiled.tar.gz
}

package() {
	install -Dm755 MarioKart64Recompiled "$pkgdir/opt/${_reponame}-bin/MarioKart64Recompiled"
	install -Dm644 recompcontrollerdb.txt "$pkgdir/opt/${_reponame}-bin/recompcontrollerdb.txt"
	cp -r assets "$pkgdir/opt/${_reponame}-bin/"

	# Install icon
	install -Dm644 "512.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"

	# Install License
	install -Dm644 "COPYING" "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
	 
	# Install .desktop file
	install -Dm644 MarioKart64Recompiled-bin.desktop "$pkgdir/usr/share/applications/MarioKart64Recompiled-bin.desktop"
	 
	# Install wrapper script to allow running from terminal using 'mariokart64recompiled'
	install -Dm755 mariokart64recompiled "$pkgdir/usr/bin/mariokart64recompiled"
}
