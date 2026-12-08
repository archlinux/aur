# Maintainer: w568w <w568w at outlook dot com>

_pkgname='zvm'
pkgname="$_pkgname-bin"
pkgver='0.9.7'
pkgrel='1'
pkgdesc='Version manager for Zig compilers (binary version)'
provides=("$_pkgname")
conflicts=("$_pkgname")
arch=('x86_64' 'aarch64' 'loong64' 'powerpc64le')
url='https://github.com/tristanisham/zvm'
license=('MIT')
source=(
  "LICENSE-$pkgver::$url/raw/refs/tags/v$pkgver/LICENSE"
  "zvm.bash"
  "path.install"
)
depends=('bash')
install=path.install
source_x86_64=(
  "$pkgname-$pkgver-x86_64.tar::$url/releases/download/v$pkgver/zvm-linux-amd64.tar"
)
source_aarch64=(
  "$pkgname-$pkgver-aarch64.tar::$url/releases/download/v$pkgver/zvm-linux-arm64.tar"
)
source_loong64=(
  "$pkgname-$pkgver-loong64.tar::$url/releases/download/v$pkgver/zvm-linux-loong64.tar"
)
source_powerpc64le=(
  "$pkgname-$pkgver-powerpc64le.tar::$url/releases/download/v$pkgver/zvm-linux-ppc64le.tar"
)

sha256sums=('0749f1e161cdf25dde3de06d35610453dbf94fc24a60e13e8c5cd7b3f460c277'
            '08cd47b1b748b3b5a6b29bd012a9d09bbd70717180debe7edcf2a2d230b2089d'
            '66da3559a9c3083f4e9dcbc288891974dac57bc4c2ed27bd4d434131ca6f65d2')
sha256sums_x86_64=('6dd5f014ae78e6b621560beadd4afa9ae2e7533f4efd50b74ff8eed1bc5fc22d')
sha256sums_aarch64=('710a73de74cf9662cf642c298673bb5eea44befc761514241ffefd4b9af7e22f')
sha256sums_loong64=('387b7d1e6bf00b9b99c3108100090a98659a872d3255615cd4e187b20268955f')
sha256sums_powerpc64le=('49ffc20b8569226a2ab772aa375961d26ee5b4a66d5b3ec68afd409ab51eb796')

build() {
  ZVM_PATH="$srcdir/.zvm" ZVM_SET_CU=0 ./zvm completion bash > "$_pkgname.bash-completion"
  ZVM_PATH="$srcdir/.zvm" ZVM_SET_CU=0 ./zvm completion zsh > "_$_pkgname"
  ZVM_PATH="$srcdir/.zvm" ZVM_SET_CU=0 ./zvm completion fish > "$_pkgname.fish"
}

package() {
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
  install -Dm755 zvm.bash "$pkgdir/usr/bin/zvm"
  install -Dm755 zvm -t "$pkgdir/usr/lib/$_pkgname/self"
  install -Dm644 "$_pkgname.bash-completion" "$pkgdir/usr/share/bash-completion/completions/$_pkgname"
  install -Dm644 "_$_pkgname" "$pkgdir/usr/share/zsh/site-functions/_$_pkgname"
  install -Dm644 "$_pkgname.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$_pkgname.fish"
}
