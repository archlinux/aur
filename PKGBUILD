# Maintainer: Huipeng <cheng.huipeng@outlook.com>
pkgname=qodercli-bin
pkgver=1.1.105
pkgrel=1
pkgdesc="Qoder Agentic CLI - Advanced AI coding agent from Alibaba"
arch=('x86_64' 'aarch64')
url="https://qoder.com/cli"
license=('LicenseRef-Qoder-Product-Service')
options=('!strip' '!debug')
provides=('qoderclibin')
conflicts=('qoder-cli')

# Common sources (LICENSE and shell completions)
source=(
  "LICENSE"
  "qodercli.bash"
  "qodercli.zsh"
  "qodercli.fish"
)

# Binary tarballs from manifest
# https://download.qoder.com/qodercli/channels/manifest.json
# Keep the packaged terms separate from the licenses in the release archives.
source_x86_64=(
  "qodercli_1.1.105_linux_amd64.tar.gz::https://qoder-ide.oss-accelerate.aliyuncs.com/qodercli/releases/1.1.105/qodercli-linux-x64.tar.gz"
)
source_aarch64=(
  "qodercli_1.1.105_linux_arm64.tar.gz::https://qoder-ide.oss-accelerate.aliyuncs.com/qodercli/releases/1.1.105/qodercli-linux-arm64.tar.gz"
)

sha256sums=('2fc59a5c9be4074cb665ea28ce8a5c860e993d2be7ce481e69e53f6d6b21d715'
             '05b097294908488635eff0341aed7a407dd93cf203ad6998958f28e6662b26f8'
             '505cca9ba52739c92cc387f427e02ca38a24f56f0b30e230ccae12493b7bd842'
             '5d48e4a87858cc4e7a18e8396fbd7a1f03d3f043a532f301662ebba54d74af86')
sha256sums_x86_64=('b54ec5ae2d25cb07d1b0f3b99617cb9a091e91616c206ea391cec8a7dbd6454d')
sha256sums_aarch64=('3da5edfd873a1dfcc546167efe0223d7cc876ae73aa9ec8063552b6c018943dd')

noextract=("${source_x86_64[0]%%::*}" "${source_aarch64[0]%%::*}")

prepare() {
  local -n sources="source_${CARCH}"
  mkdir -p "$srcdir/release"
  tar -xzf "$srcdir/${sources[0]%%::*}" -C "$srcdir/release" \
    ./qodercli ./LICENSE ./NOTICE ./THIRD-PARTY-LICENSES ./PDF-THIRD-PARTY-NOTICES.txt
}

package() {
  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm755 "$srcdir/release/qodercli" "$pkgdir/usr/bin/qodercli"
  install -Dm644 "$srcdir/LICENSE" "$licenses/LICENSE"
  install -m644 "$srcdir/release/LICENSE" "$licenses/LICENSE.upstream"
  install -m644 -t "$licenses" "$srcdir/release/"{NOTICE,THIRD-PARTY-LICENSES,PDF-THIRD-PARTY-NOTICES.txt}

  # Install shell completions
  install -Dm644 "$srcdir/qodercli.bash" \
    "$pkgdir/usr/share/bash-completion/completions/qodercli"
  install -Dm644 "$srcdir/qodercli.zsh" \
    "$pkgdir/usr/share/zsh/site-functions/_qodercli"
  install -Dm644 "$srcdir/qodercli.fish" \
    "$pkgdir/usr/share/fish/vendor_completions.d/qodercli.fish"
}
