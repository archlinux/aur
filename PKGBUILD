# Maintainer: riccardomarotti
pkgname=pi-roam-bin
pkgver=1.12.0.r202612251826
pkgrel=1
pkgdesc='Pi agent workspace and web server (official stable binaries)'
arch=('x86_64')
url='https://pi.dev/roam'
license=('MIT' 'GPL-3.0-or-later WITH GCC-exception-3.1')
depends=('glibc' 'gcc-libs' 'coreutils')
optdepends=('npm: npm plugins' 'git: Git plugins' 'openssh: remote machines')
provides=("pi-roam=${pkgver%.r*}")
conflicts=('pi-roam')
options=('!strip' '!debug')
_base=https://dl.earendil.com/pi-roam/stable/files
_roam=pi-roam-202612251826.tar.gz
_node=node-v26.15.1-esbuild-0.28.2-linux-x64-atomic-5d56a4356945d72d0279f4c3.tar.gz
_env=pi-env-1.12.0-build.202612251826-linux-x64.tar.gz
source=("$_base/$_roam" "$_base/$_node" "$_base/$_env" LICENSE)
noextract=("$_roam" "$_node" "$_env")
sha256sums=('b69a0d18d857765331dd8b400cf1a202bb94a198bf40f7af49f1339801846d09'
            '5d56a4356945d72d0279f4c3639103a393dd7d19750bddb0033239e29a54c8bf'
            '5090ed977ab3f19048a67545edac188b574af3f74d3e2d03eee02c1e45fa971d'
            '4780a6e9d4b2213784027092b8f305d49059728495fab1ddb93f3c6fb8b283c7')

package() {
    local root="$pkgdir/opt/pi-roam"
    install -dm755 "$root"/{node,pi-env} "$pkgdir/usr/bin"
    tar -xzf "$_roam" -C "$root"
    tar -xzf "$_node" -C "$root/node"
    tar -xzf "$_env" -C "$root/pi-env"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    ln -s /opt/pi-roam/bin/pi-roam "$pkgdir/usr/bin/pi-roam"
}
