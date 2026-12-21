# Maintainer: Snowy Fluffy <snowy.lnnk@gmail.com>

: ${_branch:=main}
: ${_commit=}

_pkgname=motty
pkgname="$_pkgname-git"
pkgver=0.4.100.r0.gdafac03
pkgrel=1
pkgdesc='SSH, SFTP, port forwarding, VNC/RDP and AI assistant in one native window (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/t8y2/motty'
license=('Apache-2.0')
# The binary is pure Go and opens these libraries with dlopen.
depends=(
	'cairo'
	'fontconfig'
	'glib2'
	'glibc'
	'hicolor-icon-theme'
	'libxcb'
	'pango'
	'vulkan-icd-loader'
	'xcb-util-cursor'
)
makedepends=(
	'git'
	'go'
)
optdepends=(
	'vulkan-driver: GPU rendering (vulkan-radeon, vulkan-intel, nvidia-utils, ...), drawn on the CPU without it'
	'alsa-lib: sound'
	'krb5: Kerberos (GSSAPI) authentication'
	'openssh: FIDO security keys through ssh-agent'
	'org.freedesktop.secrets: system key store for the password vault'
	'xdg-utils: open links and folders in the default applications'
)
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname" "$_pkgname-bin")
options=('!debug')

# go.mod replaces github.com/vivaui/viva with ../viva, so the framework has to sit
# next to motty. Upstream releases are built against its main branch as well.
_pkgsrc=motty
_pkgsrc_viva=viva
source=(
	"$_pkgsrc"::"git+$url.git${_commit:+#commit=$_commit}${_commit:-${_branch:+#branch=$_branch}}"
	"$_pkgsrc_viva"::"git+https://github.com/vivaui/viva.git#branch=main"
)
sha256sums=('SKIP'
            'SKIP')

_go_env() {
	export GOPATH="$srcdir/gopath"
	export GOFLAGS='-mod=readonly -modcacherw'
	export GOTOOLCHAIN=local
}

pkgver() {
	cd "$_pkgsrc"
	git describe --long --tags --abbrev=7 --match 'v[0-9]*' \
		| sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	_go_env

	# Fetch the modules now so build() can run offline.
	local dir
	for dir in "$_pkgsrc_viva" "$_pkgsrc"; do
		(cd "$dir" && go mod download)
	done
}

build() {
	_go_env

	# Viva's own command line builds the program and makes the menu entry and the
	# icon from viva.toml, the same way upstream's tools/release.sh does.
	(cd "$_pkgsrc_viva" && go build -trimpath -o "$srcdir/viva-cli" ./cmd/viva)

	rm -rf dist
	mkdir dist
	./viva-cli package -C "$_pkgsrc" --target linux --format tar.gz -o dist
	bsdtar -xf dist/"$_pkgname"-*.tar.gz -C dist --strip-components=1
}

package() {
	install -Dm755 "dist/$_pkgname" -t "$pkgdir/usr/bin/"
	install -Dm644 "dist/$_pkgname.desktop" -t "$pkgdir/usr/share/applications/"
	install -Dm644 "dist/$_pkgname.png" -t "$pkgdir/usr/share/icons/hicolor/256x256/apps/"

	cd "$_pkgsrc"
	install -Dm644 LICENSE NOTICE THIRD_PARTY_NOTICES.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}
