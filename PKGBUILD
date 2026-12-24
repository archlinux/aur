# Maintainer: Jeremy Asuncion <2176050+codemonkey800@users.noreply.github.com>
pkgname=serv-cli-bin
_ver='0.6.0'
pkgver='0.6.0'
pkgrel=1
pkgdesc='A fast, single-binary static file server with a built-in file browser and viewers (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/codemonkey800/serv'
license=('MIT')
optdepends=('ffmpeg: video and audio cover thumbnails, video metadata')
options=('!debug')
provides=('serv-cli')
conflicts=('serv-cli' 'serv-bin')
# The binary is statically linked against musl, so there is no `depends`.
# The unit is not in the dist archive, so it is fetched from the repo at the release tag.
source=("serv-cli-$_ver-serv@.service::https://raw.githubusercontent.com/codemonkey800/serv/v$_ver/packaging/systemd/serv@.service")
source_x86_64=("serv-cli-$_ver-x86_64.tar.xz::https://github.com/codemonkey800/serv/releases/download/v0.6.0/serv-cli-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("serv-cli-$_ver-aarch64.tar.xz::https://github.com/codemonkey800/serv/releases/download/v0.6.0/serv-cli-aarch64-unknown-linux-musl.tar.xz")
sha256sums=('1248f63ff3aa409362a86fc89df06470cb50d71b8857c56c1b2162c35a26cb66')
sha256sums_x86_64=('e8fb46f14f919614aca29cf94315fa900f9a7d96642a5d4e9d526367d6609cd6')
sha256sums_aarch64=('c0417c39a2a951d21a3590735aa55c0896c45e14cbdf57207a1690bb6a7ab0e5')

build() {
  cd "$srcdir/serv-cli-$CARCH-unknown-linux-musl"
  # The prebuilt binary matches $CARCH, so it runs here. Each file is a redirect, not a pipe, so a
  # failing serv fails the build instead of installing an empty file.
  ./serv --completions bash > serv.bash
  ./serv --completions zsh > _serv
  ./serv --completions fish > serv.fish
  ./serv --manpage > serv.1
}

package() {
  cd "$srcdir/serv-cli-$CARCH-unknown-linux-musl"
  install -Dm755 serv "$pkgdir/usr/bin/serv"
  install -Dm644 serv.bash "$pkgdir/usr/share/bash-completion/completions/serv"
  install -Dm644 _serv "$pkgdir/usr/share/zsh/site-functions/_serv"
  install -Dm644 serv.fish "$pkgdir/usr/share/fish/vendor_completions.d/serv.fish"
  # makepkg compresses man pages itself (the default `zipman` option).
  install -Dm644 serv.1 "$pkgdir/usr/share/man/man1/serv.1"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/serv-cli-$_ver-serv@.service" "$pkgdir/usr/lib/systemd/system/serv@.service"
}
