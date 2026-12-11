# Maintainer: archelinux maintainers (https://github.com/archelinux/archelinux/issues)
pkgbase=arche-agentic-core
pkgname=(arche-agentic-core arche-inference-defaults)
pkgver=2.0.0
pkgrel=4
pkgdesc='Local agent runtimes and opt-in inference units'
arch=('any')
url='https://github.com/archelinux/archelinux'
license=('GPL-3.0-only')
_full_deps=('python' 'go' 'uv' 'bun' 'cargo-binstall' 'ast-grep' 'tree-sitter-cli')
optdepends=('ollama: local model inference' 'llama.cpp: GGUF inference server')
makedepends=("${_full_deps[@]}")
source=('config-0::https://raw.githubusercontent.com/archelinux/archelinux/4e9930202e5288a3295de256e4cc2bf3e5b62be6/pkgs/arche-agentic-core/files/usr/lib/systemd/user/ollama.service'
        'config-1::https://raw.githubusercontent.com/archelinux/archelinux/4e9930202e5288a3295de256e4cc2bf3e5b62be6/pkgs/arche-agentic-core/files/usr/lib/systemd/user/llama-server.service'
        'config-2::https://raw.githubusercontent.com/archelinux/archelinux/4e9930202e5288a3295de256e4cc2bf3e5b62be6/airootfs/etc/skel/.config/arche/llama-server.env')
sha256sums=('a9476193df799047b302de060c17c8bff72a0e8dfea4851d6d3f3b5d082a1cdd' '43446fd9661325bbf7bf8c822fdf66ed9f74603b8001330627f70bd12c4349dc' 'd02ecc9cdcdc9be7f6773e3d5392207da17f639bbe8fa08fc66edfcec57d7ab2')
backup=()
package_arche-inference-defaults() {
  pkgdesc='Opt-in user services for local model servers'
  install -Dm644 "$srcdir/config-0" "$pkgdir/usr/lib/systemd/user/ollama.service"
  install -Dm644 "$srcdir/config-1" "$pkgdir/usr/lib/systemd/user/llama-server.service"
  install -Dm644 "$srcdir/config-2" "$pkgdir/usr/share/arche/skel/.config/arche/llama-server.env"
}

package_arche-agentic-core() {
  depends=(arche-inference-defaults "${_full_deps[@]}")
}
