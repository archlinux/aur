# Maintainer: Henry-ZHR <henry-zhr@qq.com>
pkgname=codex-auth
pkgver=0.4.1
pkgrel=1
pkgdesc="A CLI tool to switch and manage Codex accounts"
arch=('x86_64' 'aarch64')
url="https://github.com/Loongphy/codex-auth"
license=('MIT')
depends=('glibc')
makedepends=('git' 'zig')
optdepends=('openai-codex: adding accounts easier')
source=("${pkgname}::git+${url}.git#tag=v${pkgver}")
sha512sums=('65a952a5cad2d5ccf746caf501f1aef3a20546a5c05b8bcb1f8a89ce005e69f1cd1e437a297344dfde5fc8d67c793c7abd0884ac36d234616c90638155de2ab7')

build() {
  cd "${pkgname}"
  DESTDIR=build zig build -Doptimize=ReleaseSafe --prefix /usr

  cd build
  usr/bin/codex-auth completion bash >bash-completion
  usr/bin/codex-auth completion fish >fish-completion
  usr/bin/codex-auth completion zsh >zsh-completion
}

package() {
  cd "${pkgname}"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  cd build
  install -Dm755 usr/bin/codex-auth "${pkgdir}/usr/bin/codex-auth"
  install -Dm644 bash-completion "${pkgdir}/usr/share/bash-completion/completions/codex-auth"
  install -Dm644 fish-completion "${pkgdir}/usr/share/fish/vendor_completions.d/codex-auth.fish"
  install -Dm644 zsh-completion "${pkgdir}/usr/share/zsh/site-functions/_codex-auth"
}
