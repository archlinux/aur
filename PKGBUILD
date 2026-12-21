# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=pi-roam
_piver=1.10.0
_commit=0f4cef67ba340911232e75aa98f378e8e7238126
pkgver=${_piver}.r3324.g${_commit:0:9}
pkgrel=1
pkgdesc="Personal Pi AI agent server with a web interface and per-session workers"
arch=('x86_64' 'aarch64')
url="https://github.com/earendil-works/pi"
license=('MIT')
depends=('nodejs' 'pi-env')
makedepends=('npm')
optdepends=(
  'npm: for installing and managing npm-based Pi Roam plugins'
  'git: for installing plugins from Git repositories'
  'openssh: for connecting to remote machines over SSH'
)
options=('!strip' '!debug')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz"
        "pi-ai-${_piver}.tgz::https://registry.npmjs.org/@earendil-works/pi-ai/-/pi-ai-${_piver}.tgz"
        'arch-release.patch')
sha256sums=('28555f4ba60203833e8906748b88b4f8dca99a9a23ed353ead3fd64115fa5c2a'
            'f420440083d4019e957ebaa8cad67d81873c666232f088b9bc4dd4ae558d7c11'
            '995f6dd12149ac8e46e2258fd8085a3911cd94d979e99504ca97dc7b5be1538c')

prepare() {
  cd "pi-${_commit}"

  patch -Np1 -i "${srcdir}/arch-release.patch"
  rm -rf packages/ai/src/providers/data packages/env/bin
  cp -a "${srcdir}/package/dist/providers/data" packages/ai/src/providers/
}

build() {
  cd "pi-${_commit}"

  npm ci --cache "${srcdir}/npm-cache" --ignore-scripts --no-audit --no-fund

  npm --cache "${srcdir}/npm-cache" run release:roam:local -- --out "${srcdir}/release" --force --skip-test
}

package() {
  cd "pi-${_commit}"

  local mod_dir="/usr/lib/node_modules/$pkgname"

  install -dm755 "$pkgdir/$mod_dir/node_modules" \
                 "$pkgdir/usr/bin" \
                 "$pkgdir/usr/share/doc/$pkgname"

  cp -a "${srcdir}"/release/install/node_modules/* "$pkgdir/$mod_dir/node_modules/"

  local daemon_dir="$mod_dir/node_modules/@earendil-works/pi-env/bin/pi-env-linux-$(node -p process.arch)"
  install -dm755 "$pkgdir/$daemon_dir"
  ln -s /usr/bin/pi-env "$pkgdir/$daemon_dir/pi-env"
  ln -s "$mod_dir/node_modules/@earendil-works/pi-roam/dist/pi-roam.js" "$pkgdir/usr/bin/pi-roam"

  cp -r apps/roam/{docs,examples} "$pkgdir/usr/share/doc/$pkgname/"
  install -m644 apps/roam/README.md "$pkgdir/usr/share/doc/$pkgname/"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
