# Maintainer: taxin-404 <taxin404@duck.com>
pkgname=bclone-bin
pkgver=1.76.2
pkgrel=1
pkgdesc="rclone with Alist, Alldebrid, iCloud Photos, Teldrive, Terabox, Tmpfs and unofficial Google Photos support"
arch=(x86_64 aarch64 armv7h)
url="https://github.com/BenjiThatFoxGuy/bclone"
license=(MIT)
depends=(glibc)
optdepends=("fuse3: for rclone mount")
provides=(rclone bclone)
conflicts=(rclone bclone)
options=('!strip' '!debug')
source=("https://raw.githubusercontent.com/BenjiThatFoxGuy/bclone/refs/tags/v${pkgver}/COPYING")
source_aarch64=("${url}/releases/download/v${pkgver}/bclone-v${pkgver}-linux-arm64.zip")
source_armv7h=("${url}/releases/download/v${pkgver}/bclone-v${pkgver}-linux-arm-v7.zip")
source_x86_64=("${url}/releases/download/v${pkgver}/bclone-v${pkgver}-linux-amd64.zip")
sha256sums=('8cd2e9e750b90a04b7d82dbbca3930c696ae0309d7c10464f90a44f45754cd04')
sha256sums_x86_64=('abd249b27139cd2372183b8c65425f9b4da335b1581ea11bd221dc389c347328')
sha256sums_aarch64=('82c0c4ad033921e879fcd96b5a42ec2f44bcd3bc624f175e894001c7f24151e6')
sha256sums_armv7h=('c1f029287399585dbb8c3fa28bd6d3dbec9d9c9f442b35f6389318fce7331e97')

prepare() {
	cd "$(find . -type d -regex ".*/bclone-v${pkgver}-linux-\(amd64\|arm64\|arm-v7\)")"

	./bclone genautocomplete bash rclone.bash_completion
	./bclone genautocomplete zsh rclone.zsh_completion
	./bclone genautocomplete fish rclone.fish_completion
}

package() {
	cd "$(find . -type d -regex ".*/bclone-v${pkgver}-linux-\(amd64\|arm64\|arm-v7\)")"

	install -D bclone "$pkgdir"/usr/bin/bclone
	ln -s bclone "$pkgdir"/usr/bin/rclone
	install -Dm644 rclone.bash_completion "$pkgdir"/usr/share/bash-completion/completions/rclone
	install -Dm644 rclone.zsh_completion "$pkgdir"/usr/share/zsh/site-functions/_rclone
	install -Dm644 rclone.fish_completion "$pkgdir"/usr/share/fish/vendor_completions.d/rclone.fish
	install -Dm644 ../COPYING "$pkgdir"/usr/share/licenses/$pkgname/COPYING
	install -Dm644 rclone.1 "$pkgdir"/usr/share/man/man1/rclone.1
	install -d "$pkgdir"/usr/share/doc/$pkgname
	install -t "$pkgdir"/usr/share/doc/$pkgname -m644 README.html README.txt
}
