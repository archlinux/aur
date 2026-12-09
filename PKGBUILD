# Maintainer: Huipeng <cheng.huipeng@outlook.com>
pkgname=qodercli-bin
pkgver=1.1.109
pkgrel=1
pkgdesc="Qoder Agentic CLI - Advanced AI coding agent from Alibaba"
arch=('x86_64' 'aarch64')
url="https://qoder.com/cli"
license=('LicenseRef-Qoder-Product-Service')
depends=('glibc')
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
# LICENSE contains the English terms extracted from https://qoder.com/product-service
source_x86_64=(
  "qodercli_1.1.109_linux_amd64.tar.gz::https://qoder-ide.oss-accelerate.aliyuncs.com/qodercli/releases/1.1.109/qodercli-linux-x64.tar.gz"
)
source_aarch64=(
  "qodercli_1.1.109_linux_arm64.tar.gz::https://qoder-ide.oss-accelerate.aliyuncs.com/qodercli/releases/1.1.109/qodercli-linux-arm64.tar.gz"
)

# Both release archives contain their own LICENSE at the archive root.
noextract=("${source_x86_64[0]%%::*}" "${source_aarch64[0]%%::*}")

sha256sums=('2fc59a5c9be4074cb665ea28ce8a5c860e993d2be7ce481e69e53f6d6b21d715'
             '84273d7b4d35337179bced14a7568f9dfdf26f67e35811f02f05bc73d2d583d6'
             'd6eaa7a447ceea91fab304fc40e138f92958267a65f07f2c3b4b5577f5545f55'
             '7f4906d05c0ca8f9698002e992e4b9040ea322e738aa3501ded469bb2c9562d6')
sha256sums_x86_64=('4d49483e0d87bfc391bc5491eb672dbc47ba0280fdc41403fa032aa32066c41d')
sha256sums_aarch64=('cb95cd0ba1c450a39ec9111b1c251781669673d4349aa216f92e99019019c70e')

prepare() {
  local -n release="source_${CARCH}"
  mkdir -p "$srcdir/release"
  tar -xzf "$srcdir/${release[0]%%::*}" -C "$srcdir/release" \
    ./qodercli ./LICENSE ./NOTICE ./THIRD-PARTY-LICENSES ./PDF-THIRD-PARTY-NOTICES.txt
}

package() {
  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm755 "$srcdir/release/qodercli" "$pkgdir/usr/bin/qodercli"
  install -Dm644 "$srcdir/LICENSE" "$licenses/LICENSE"
  install -Dm644 "$srcdir/release/LICENSE" "$licenses/LICENSE.upstream"
  install -m644 -t "$licenses" "$srcdir/release/"{NOTICE,THIRD-PARTY-LICENSES,PDF-THIRD-PARTY-NOTICES.txt}

  # Install shell completions
  install -Dm644 "$srcdir/qodercli.bash" \
    "$pkgdir/usr/share/bash-completion/completions/qodercli"
  install -Dm644 "$srcdir/qodercli.zsh" \
    "$pkgdir/usr/share/zsh/site-functions/_qodercli"
  install -Dm644 "$srcdir/qodercli.fish" \
    "$pkgdir/usr/share/fish/vendor_completions.d/qodercli.fish"
}
