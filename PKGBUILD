# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: GermanEmpire

pkgauthor=GermanEmpire
pkgname=termos
pkgver=0.3.13
pkgrel=1
pkgdesc='A keyboard-first window manager for terminal apps'

arch=('x86_64' 'aarch64')
license=('GPL-3.0-or-later')
url="https://github.com/${pkgauthor}/${pkgname}"

provides=("${pkgname}")

makedepends=('cargo')
depends=('glibc' 'libgcc' 'systemd')
optdepends=(
	'kbd: console fonts on a bare TTY (setfont)'
	'gpm: mouse on a bare TTY'
	'cage: termos as a session on the graphical login screen'
	'foot: terminal for the login screen session'
	'wlr-randr: screen resolution and scale in the login screen session'
	'ttf-nerd-fonts-symbols-mono: icons on the top bar'
	'brightnessctl: screen brightness keys and bar module'
	'wireplumber: volume keys and bar module (wpctl)'
	'libpulse: volume keys and bar module (pactl)'
	'alsa-utils: volume keys and bar module (amixer)'
	'wl-clipboard: system clipboard on Wayland'
	'xclip: system clipboard on X11'
	'btop: default CPU/RAM bar click action'
	'networkmanager: default network bar click action (nmtui)'
)

install=${pkgname}.install

_tag="${pkgver/_/-}"

source=("$pkgname-$_tag.tar.gz::$url/archive/v$_tag.tar.gz")
sha256sums=('0cfb1a3aac1496a6e7a0b50da3f82a111691108e4457d1d3e8865a694e23b179')


prepare() {
	cd "${pkgname}-${_tag}"

	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "${pkgname}-${_tag}"

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "${pkgname}-${_tag}"

	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --release -- \
		--skip "pty::tests::runs_a_command_and_reports_exit"
}

package() {
	cd "${pkgname}-${_tag}"

	install -Dm755 target/release/${pkgname} -t "${pkgdir}/usr/bin/"
	install -Dm755 packaging/${pkgname}-service -t "${pkgdir}/usr/bin/"

	install -Dm644 packaging/systemd/${pkgname}@.service -t "${pkgdir}/usr/lib/systemd/system/"

	install -Dm644 packaging/profile.d/${pkgname}.sh -t "${pkgdir}/etc/profile.d/"
	install -Dm644 packaging/fish/${pkgname}.fish -t "${pkgdir}/usr/share/fish/vendor_conf.d/"
	install -Dm644 packaging/wayland-sessions/${pkgname}.desktop packaging/wayland-sessions/${pkgname}-tty.desktop -t "${pkgdir}/usr/share/wayland-sessions/"

	install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/$pkgname/"

	install -Dm644 config.example.toml -t "${pkgdir}/usr/share/doc/$pkgname/config/"
	install -Dm644 colors/*.toml -t "${pkgdir}/usr/share/doc/$pkgname/colors/"
	install -Dm644 docs/*.md -t "${pkgdir}/usr/share/doc/$pkgname/docs/"

	install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/$pkgname/"
}
