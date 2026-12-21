pkgname=odn-bin
pkgver=0.1.0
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
sha256sums_x86_64=('dc557719ddd4511c04b01dd9e1d8ad7f80d7d98c482729f579163171de304a69'
                   '14988b9b3c9280469f48fe15a11bd6ef25ee1950426250a579bb3d25d376493d')
sha256sums_aarch64=('3aa18714b730dd85c0bee4bb9a2710c14f0660ad85f9f1a5e2260e7d77133e91'
                    'e4f9c9457847ffb31c0cf74b56f8c84d6800f08b5cfa50bf147b1e93bb9ff7ae')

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
