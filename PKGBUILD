# Maintainer: Brenek Harrison <brenekharrison @ gmail d0t com>
# Contributor: Daurnimator <daurnimator@archlinux.org>
# Contributor: Bjorn Neergaard (neersighted) <bjorn@neersighted.com>
# Contributor: Peter Sutton (foxxy) <foxxy@foxdogstudios.com>

pkgname=ngrok
pkgver=3.39.17
pkgrel=1
pkgdesc='A tunneling, reverse proxy for developing and understanding networked, HTTP services'
url='https://ngrok.com'
license=('LicenseRef-custom')
arch=('i686' 'x86_64' 'armv7h' 'aarch64')
optdepends=('bash-completion: Bash completion support')
source=("TERMS-OF-SERVICE.txt")
source_x86_64=("https://bin.equinox.io/a/6P88WK5Fi22/ngrok-v3-3.39.17-linux-amd64.tar.gz")
source_i686=("https://bin.equinox.io/a/jBpcwXUxuyz/ngrok-v3-3.39.17-linux-386.tar.gz")
source_armv7h=("https://bin.equinox.io/a/fLyeqj4Qbgi/ngrok-v3-3.39.17-linux-arm.tar.gz")
source_aarch64=("https://bin.equinox.io/a/arJCphNYGdF/ngrok-v3-3.39.17-linux-arm64.tar.gz")
sha256sums=('d1fce3c7e78d5f7e5307238ee5f371b7a10911aeb249e3358e945eaa8cf2f1b2')
sha256sums_i686=('e6c7a6fab74fad3ab5e6037b07e26fb841ca974e2e49b90458704f1f9b8ef7c8')
sha256sums_x86_64=('dd09de717b3305fdec16d7a4595bc51cb374e7bc0bc1e89f4e8837ecfb9ab308')
sha256sums_armv7h=('8d51ff1d18560b8321f14f44b603af8ea236e0887d7990c2162c010347a7137c')
sha256sums_aarch64=('d52eb5bd1729fe3d0025fdedbbb8530b7acd247569ec2b2e504d81ec626ef16f')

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
