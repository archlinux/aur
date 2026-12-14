# Maintainer: Samuel Bernard <samuel.bernard@gmail.com>
pkgname=almond
pkgver=0.16.0
pkgrel=1
_scalaver=3.9.0
pkgdesc="A scala kernel for Jupyter"
arch=('any')
url="https://almond.sh/"
license=('BSD')
makedepends=('coursier' 'jq')
depends=('java-runtime>=17' 'jupyter-notebook-shim')

# Regarding versions:
#  - https://almond.sh/docs/install-versions
#  - https://repo1.maven.org/maven2/sh/almond/

source=("kernel.json.template")
md5sums=('c8015b7cd10ab14c914eb688c3886703')

package() {
  cd "${srcdir}"

  export SCALA_VERSION=${_scalaver}
  export ALMOND_VERSION=${pkgver}

  export COURSIER_CACHE="$pkgdir/usr/share/almond/coursier/cache"
  mkdir -p $COURSIER_CACHE
  export COURSIER_JVM_CACHE="$pkgdir/usr/share/almond/coursier/jvm_cache"
  mkdir -p $COURSIER_JVM_CACHE

  coursier bootstrap sh.almond::scala-kernel:$ALMOND_VERSION \
    --scala $SCALA_VERSION \
    --embed-files=false \
    --output almond --force

  ./almond --install --jupyter-path "$pkgdir/usr/share/jupyter/kernels/" \
    --display-name "Scala ${SCALA_VERSION} (almond ${ALMOND_VERSION})"

  # Almond 0.16 pins the build-time Java path and JAVA_HOME in the kernel spec.
  # Use the runtime default so changing Java later does not leave a stale path.
  local kernel="$pkgdir/usr/share/jupyter/kernels/scala/kernel.json"
  jq --arg pkgdir "$pkgdir" \
    '.argv |= map(ltrimstr($pkgdir)) | .argv[0] = "java" | del(.env.JAVA_HOME)' \
    "$kernel" > "$kernel.tmp"
  mv "$kernel.tmp" "$kernel"
}

#
# makepkg --printsrcinfo > .SRCINFO
#
