# Maintainer: Brenek Harrison <brenekharrison @ gmail d0t com>
# Contributor: Daurnimator <daurnimator@archlinux.org>
# Contributor: Bjorn Neergaard (neersighted) <bjorn@neersighted.com>
# Contributor: Peter Sutton (foxxy) <foxxy@foxdogstudios.com>

pkgname=ngrok
pkgver=3.39.14
pkgrel=1
pkgdesc='A tunneling, reverse proxy for developing and understanding networked, HTTP services'
url='https://ngrok.com'
license=('LicenseRef-custom')
arch=('i686' 'x86_64' 'armv7h' 'aarch64')
optdepends=('bash-completion: Bash completion support')
source=("TERMS-OF-SERVICE.txt")
source_x86_64=("https://bin.equinox.io/a/4aBgazkK4kp/ngrok-v3-3.39.14-linux-amd64.tar.gz")
source_i686=("https://bin.equinox.io/a/i6FB4tUnDAp/ngrok-v3-3.39.14-linux-386.tar.gz")
source_armv7h=("https://bin.equinox.io/a/5mraPMztPZT/ngrok-v3-3.39.14-linux-arm.tar.gz")
source_aarch64=("https://bin.equinox.io/a/meLh4QDkkBK/ngrok-v3-3.39.14-linux-arm64.tar.gz")
sha256sums=('d1fce3c7e78d5f7e5307238ee5f371b7a10911aeb249e3358e945eaa8cf2f1b2')
sha256sums_i686=('86f0fd2e240413878e405a3f53d591fdfa634a3c22fa18214f456a0d8b9a6aa4')
sha256sums_x86_64=('51ed7e62432045c6097a84a3bfc5a6c7a6cdde7f6dea14fafdb17534b32499b5')
sha256sums_armv7h=('ec77667fe4e431816d8814b192263bd80505f84b14d2174ffcdfd0354086dc2a')
sha256sums_aarch64=('d660e1b310fcb72e0e7bece4c4f1459a2a95628131c00ce31599edea4834346b')

# In order to make Ngrok's built-in updater happy, we need to avoid modifying the binary
options=(!strip)

package() {
  BASH_COMPLETION_DIR="$pkgdir/usr/share/bash-completion/completions"
  ZSH_COMPLETION_DIR="$pkgdir/usr/share/zsh/site-functions"

  # Copy terms of service to license directory
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" TERMS-OF-SERVICE.txt

  cd "${srcdir}"

  # Install the program.
  install -Dm755 "ngrok" "${pkgdir}/usr/bin/ngrok"

  # Generate completion for bash and zsh
  mkdir -p "$BASH_COMPLETION_DIR" "$ZSH_COMPLETION_DIR"
  SHELL=/usr/bin/bash ${pkgdir}/usr/bin/ngrok completion > "$BASH_COMPLETION_DIR/ngrok"
  SHELL=/usr/bin/zsh ${pkgdir}/usr/bin/ngrok completion  > "$ZSH_COMPLETION_DIR/_ngrok"
}

# vim: ft=sh ts=2 sw=2 et
