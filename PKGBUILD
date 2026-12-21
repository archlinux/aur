pkgname=odn-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Command-line tool for Odin projects and toolchains'
arch=('x86_64' 'aarch64')
url='https://github.com/skorotkiewicz/just-odin'
license=('MIT')
optdepends=('gcc: build native Odin executables'
            'git: initialize repositories in new projects'
            'bash-completion: load Bash completions automatically'
            'wasmtime: run WASI modules'
            'emscripten: build sites using the Emscripten backend')
provides=("odn=$pkgver")
conflicts=('odn' 'odn-git')
options=('!strip' '!debug')

_release="$url/releases/download/v$pkgver"
_x86_64="odn-$pkgver-linux-x86_64.tar.gz"
_aarch64="odn-$pkgver-linux-aarch64.tar.gz"
source_x86_64=("$_release/$_x86_64" "$_release/$_x86_64.sha256")
source_aarch64=("$_release/$_aarch64" "$_release/$_aarch64.sha256")
# prepare() verifies the published SHA-256 before extracting.
noextract=("$_x86_64" "$_aarch64")
sha256sums_x86_64=('91a543c53743b179dd680a8f321d3350853ed20ba64b98f23c988bdfbb7d920d'
                   '101ee2df7ed8a39d53d63f8566d63f260fc2c8d0b3a987dc422b5a9a91c65bb3')
sha256sums_aarch64=('71f310318062dd89085728cacd25e3bc27a1da599ac56424dbd9bc240c7e8ed3'
                    'fac23d88c42f96f9c9a09207dfc20776d577e8421e60c959d6e67f72dba28c9a')

prepare() {
  cd "$srcdir"
  local archive="odn-$pkgver-linux-$CARCH.tar.gz" digest
  read -r digest _ < "$archive.sha256"
  if [[ ! $digest =~ ^[[:xdigit:]]{64}$ ]]; then
    printf 'Invalid SHA-256 for %s\n' "$archive" >&2
    return 1
  fi
  printf '%s  %s\n' "$digest" "$archive" | sha256sum --strict -c -
  mkdir -p odn-release
  bsdtar -xf "$archive" -C odn-release
}

package() {
  cd "$srcdir/odn-release"
  install -Dm755 odn "$pkgdir/usr/bin/odn"
  install -Dm644 odn.bash "$pkgdir/usr/share/bash-completion/completions/odn"
  install -Dm644 _odn "$pkgdir/usr/share/zsh/site-functions/_odn"
  install -Dm644 README.md "$pkgdir/usr/share/doc/odn/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
