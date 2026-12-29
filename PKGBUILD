# Maintainer: taxin-404 <taxin404 at duck dot com>
# Contributor: avscs <avscs at proton dot me>
pkgname=bclone-bin
pkgver=1.76.5
pkgrel=1
pkgdesc="rclone fork with extra cloud storage backends, e621 and gotohp support"
arch=(x86_64 aarch64 armv7h)
url="https://github.com/BenjiThatFoxGuy/bclone"
license=(MIT)
optdepends=("fuse3: for rclone mount")
provides=(rclone bclone)
conflicts=(rclone bclone)
options=('!strip' '!debug')
source=("https://raw.githubusercontent.com/BenjiThatFoxGuy/bclone/refs/tags/v${pkgver}/COPYING")
source_aarch64=("${url}/releases/download/v${pkgver}/bclone-v${pkgver}-linux-arm64.zip")
source_armv7h=("${url}/releases/download/v${pkgver}/bclone-v${pkgver}-linux-arm-v7.zip")
source_x86_64=("${url}/releases/download/v${pkgver}/bclone-v${pkgver}-linux-amd64.zip")
sha256sums=('8cd2e9e750b90a04b7d82dbbca3930c696ae0309d7c10464f90a44f45754cd04')
sha256sums_x86_64=('8a9c1aae694df6c4c9047d55c4b6164cd0627a318650f8472cb55df5c8e305a7')
sha256sums_aarch64=('fbb676af3c88e1c24291d2d1afffd4d40d7e63eedde9982de7cd434939ae9140')
sha256sums_armv7h=('31f714ba041215882f7b5324a6a73f5e78a76b27c64991627969aecd329ad8b8')

_bclone_archive_arch() {
	case "$CARCH" in
		x86_64) printf '%s\n' amd64 ;;
		aarch64) printf '%s\n' arm64 ;;
		armv7h) printf '%s\n' arm-v7 ;;
		*) printf 'Unsupported architecture: %s\n' "$CARCH" >&2; return 1 ;;
	esac
}

prepare() {
	local archive_arch
	archive_arch="$(_bclone_archive_arch)" || return 1
	cd "$srcdir/bclone-v${pkgver}-linux-${archive_arch}"

	./bclone genautocomplete bash rclone.bash_completion
	./bclone genautocomplete zsh rclone.zsh_completion
	./bclone genautocomplete fish rclone.fish_completion
}

package() {
	local archive_arch
	archive_arch="$(_bclone_archive_arch)" || return 1
	cd "$srcdir/bclone-v${pkgver}-linux-${archive_arch}"

	install -D bclone "$pkgdir"/usr/bin/bclone
	ln -s bclone "$pkgdir"/usr/bin/rclone
	install -Dm644 rclone.bash_completion "$pkgdir"/usr/share/bash-completion/completions/rclone
	install -Dm644 rclone.zsh_completion "$pkgdir"/usr/share/zsh/site-functions/_rclone
	install -Dm644 rclone.fish_completion "$pkgdir"/usr/share/fish/vendor_completions.d/rclone.fish
	install -Dm644 ../COPYING "$pkgdir"/usr/share/licenses/$pkgname/COPYING
	install -Dm644 rclone.1 "$pkgdir"/usr/share/man/man1/rclone.1
	ln -s rclone.1 "$pkgdir"/usr/share/man/man1/bclone.1
	install -d "$pkgdir"/usr/share/doc/$pkgname
	install -t "$pkgdir"/usr/share/doc/$pkgname -m644 README.html README.txt
}
