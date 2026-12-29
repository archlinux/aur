# Maintainer: Amin Vakil <info at aminvakil dot com>

_pkgname=tsunami-security-scanner-plugins
pkgname=google-tsunami-security-scanner-plugins-git
pkgver=r1717.ad06b823
pkgrel=2
pkgdesc="A central repository for many useful Tsunami Security Scanner plugins"
arch=(any)
url="https://github.com/google/tsunami-security-scanner-plugins"
license=('Apache-2.0')
makedepends=('git' 'jdk21-openjdk' 'gradle8' 'protobuf')
depends=('java-runtime>=21')
source=("git+${url}.git")

sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  find community doyensec facebook google govtech templated -name build.gradle \
    -printf 'includeBuild "%h"\n' > settings.gradle

  cat > build.gradle <<'EOF'
tasks.register('assemblePlugins', Sync) {
    into layout.buildDirectory.dir('plugins')
    gradle.includedBuilds.each { plugin ->
        dependsOn plugin.task(':jar')
        from("${plugin.projectDir}/build/libs") { include '*.jar' }
    }
}
EOF
}

build() {
  cd "$_pkgname"
  JAVA_HOME=/usr/lib/jvm/java-21-openjdk gradle8 -Dorg.gradle.jvmargs=-Xmx1g assemblePlugins
}

package() {
  cd "$_pkgname"
  install -Dm644 -t "$pkgdir/opt/$_pkgname" build/plugins/*.jar
}

