# Maintainer: SelfRef <arch@selfref.dev>

_pkgbase=howdy
_models_commit=fd81b6308a6a73d4ce08859eb2f4b628a21e27a2
pkgname="$_pkgbase-bin"
pkgver=3.0.2
pkgrel=2
pkgdesc="Windows Hello style facial authentication for Linux"
arch=('x86_64')
url="https://github.com/boltgolt/howdy"
license=('MIT')
depends=('libinih' 'libevdev' 'pam' 'python' 'python-dlib' 'python-opencv')
provides=("$_pkgbase")
conflicts=("$_pkgbase")
backup=('etc/howdy/config.ini')
install=howdy.install
source=(
	"$_pkgbase-$pkgver.deb::https://github.com/boltgolt/howdy/releases/download/v$pkgver/howdy_${pkgver}_amd64.deb"
	"https://github.com/davisking/dlib-models/raw/$_models_commit/dlib_face_recognition_resnet_model_v1.dat.bz2"
	"https://github.com/davisking/dlib-models/raw/$_models_commit/mmod_human_face_detector.dat.bz2"
	"https://github.com/davisking/dlib-models/raw/$_models_commit/shape_predictor_5_face_landmarks.dat.bz2"
	"polkit-agent-helper-howdy.conf"
)
noextract=("$_pkgbase-$pkgver.deb")
sha256sums=('6c48fea3e231bb2a397169fe817a13295ac515e56e51a6df341cfdd4f1822d47'
            'abb1f61041e434465855ce81c2bd546e830d28bcbed8d27ffbe5bb408b11553a'
            'db9e9e40f092c118d5eb3e643935b216838170793559515541c56a2b50d9fc84'
            '6e787bbebf5c9efdb793f6cd1f023230c4413306605f24f299f12869f95aa472'
            '2283fc4684751caa41e87023755bba5c3468475b6ed632b13a4ac6e9c748c512')

prepare() {
	rm -rf howdy && mkdir howdy
	bsdtar -xOf "$_pkgbase-$pkgver.deb" data.tar.zst | bsdtar -xf - -C howdy
}

package() {
	cd "$_pkgbase"

	# Debian installs into /lib, which is /usr/lib on Arch
	install -dm755 "$pkgdir/usr/lib"
	cp -r lib/security "$pkgdir/usr/lib/"
	install -Dm755 usr/bin/howdy -t "$pkgdir/usr/bin"

	install -Dm644 etc/howdy/config.ini -t "$pkgdir/etc/howdy"
	install -Dm755 etc/howdy/dlib-data/install.sh -t "$pkgdir/etc/howdy/dlib-data"
	install -Dm644 etc/howdy/dlib-data/Readme.md -t "$pkgdir/etc/howdy/dlib-data"
	install -Dm644 "$srcdir"/*.dat -t "$pkgdir/etc/howdy/dlib-data"

	install -dm755 "$pkgdir/usr/share"
	cp -r usr/share/{bash-completion,howdy,man} "$pkgdir/usr/share/"
	install -Dm644 usr/share/doc/howdy/copyright "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	# Workaround for polkit 127+ breaking howdy (boltgolt/howdy#1077)
	install -Dm644 "$srcdir/polkit-agent-helper-howdy.conf" \
		"$pkgdir/usr/lib/systemd/system/polkit-agent-helper@.service.d/10-howdy.conf"
}
