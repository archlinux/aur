# Maintainer: Brenek Harrison <brenekharrison @ gmail d0t com>
# Contributor: Daurnimator <daurnimator@archlinux.org>
# Contributor: Bjorn Neergaard (neersighted) <bjorn@neersighted.com>
# Contributor: Peter Sutton (foxxy) <foxxy@foxdogstudios.com>

pkgname=ngrok
pkgver=3.39.16
pkgrel=1
pkgdesc='A tunneling, reverse proxy for developing and understanding networked, HTTP services'
url='https://ngrok.com'
license=('LicenseRef-custom')
arch=('i686' 'x86_64' 'armv7h' 'aarch64')
optdepends=('bash-completion: Bash completion support')
source=("TERMS-OF-SERVICE.txt")
source_x86_64=("https://bin.equinox.io/a/czMR7VWvk45/ngrok-v3-3.39.16-linux-amd64.tar.gz")
source_i686=("https://bin.equinox.io/a/gP3vN818DsF/ngrok-v3-3.39.16-linux-386.tar.gz")
source_armv7h=("https://bin.equinox.io/a/ktZr5mi3xqk/ngrok-v3-3.39.16-linux-arm.tar.gz")
source_aarch64=("https://bin.equinox.io/a/hJzEmt8HytF/ngrok-v3-3.39.16-linux-arm64.tar.gz")
sha256sums=('d1fce3c7e78d5f7e5307238ee5f371b7a10911aeb249e3358e945eaa8cf2f1b2')
sha256sums_i686=('6ba1686c22456c463c25dd4d47966337fbfab513b6bda165feeb19f94ef87842')
sha256sums_x86_64=('cdbf5c546bab1fd53cfe7444e6e58784ea5247d489ee3c1f57da18c3dcf69836')
sha256sums_armv7h=('7204b1789a2a782f184941d0b08b351e45b0e1f9df96d4ca39b8057fef6ea10f')
sha256sums_aarch64=('86782616e19867373167f226ec2512532bed1744e838e2cb24cc9e47b956f5db')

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
