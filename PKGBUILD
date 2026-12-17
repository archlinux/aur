# Maintainer: SelfRef <arch@selfref.dev>

_pkgbase=biopass
pkgname="$_pkgbase"
pkgver=2.2.0
pkgrel=1
pkgdesc='An alternative to Windows Hello/Howdy'
arch=('x86_64')
url='https://github.com/TickLabVN/biopass'
license=('MIT')
depends=('libwebkit2gtk-4.1.so' 'libturbojpeg.so' 'libtss2-esys.so' 'libcrypt.so'
         'libyaml' 'libelf' 'libunwind' 'pam' 'polkit' 'gstreamer' 'gst-plugins-good')
optdepends=('libayatana-appindicator: for tray icon support'
            'fprintd: for fingerprint authentication')
makedepends=('git' 'bun' 'cmake' 'rust' 'cli11' 'meson' 'ninja'
             'python-jinja' 'python-yaml' 'python-ply')
provides=("$_pkgbase")
conflicts=("$_pkgbase")
options=(!lto !debug)
install='setup.install'
source=("$_pkgbase::git+https://github.com/TickLabVN/biopass.git#tag=$pkgver")
sha256sums=('5336b2141ceb173939f874755d2779aac67a99a2623014c2703c97f2a7b2c1c5')

prepare() {
	cd "$_pkgbase"
	sed -i 's/--buildtype=release/--buildtype=release -Dwerror=false/' \
		auth/BundleLibcamera.cmake
}

build() {
	cd "$_pkgbase"
	rm -rf app/src-tauri/target/release/bundle/deb/*
	make build
}

package() {
	cd "$_pkgbase"
	cp -r app/src-tauri/target/release/bundle/deb/biopass_*_amd64/data/* "$pkgdir"
	mv "$pkgdir/lib/security" "$pkgdir/usr/lib/security"
	rm -rf "$pkgdir/lib"
}
