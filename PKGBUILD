# Maintainer: MaoYaoTang <maoyaotang@163.com>

pkgname=uniscrcpy-git
pkgver=v1.0.0.r0.g7a73b46
pkgrel=1
pkgdesc="把 安卓 · iOS · 鸿蒙 NEXT 三端手机的实时画面投到桌面并用键鼠反向控制—— 打开即用：JRE 与全部设备侧工具链内置在安装包中，零环境配置， 一台电脑同时驱动多台设备。"
arch=('x86_64' 'aarch64')
url="https://github.com/taxiao213/uniscrcpy"
license=('Apache-2.0')

makedepends=('maven' 'jdk27-openjdk')
depends=(
  'alsa-lib'
  'libx11'
  'libxau'
  'libxcb'
  'libxdmcp'
  'libxext'
  'libxi'
  'libxrender'
  'libxtst'
  'xdg-utils'
  'hicolor-icon-theme'
)
optdepends=(
  'scrcpy: 投屏核心程序（必需功能）'
)

provides=('uniscrcpy')
conflicts=('uniscrcpy-bin' ${pkgname%-git})

source=(
  "git+$url.git"
)
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/${pkgname%-git}"
  git describe --long --tags --abbrev=7  | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "${srcdir}/${pkgname%-git}"
  local APP=uniscrcpy
  local VER
  VER=$(mvn -q help:evaluate -Dexpression=project.version -DforceStdout)
  local APP_VER="${VER//-SNAPSHOT/}"
  local JAR="target/$APP-$VER.jar"

  mvn -q package -DskipTests
  rm -rf target/libs
  mvn -q dependency:copy-dependencies -DincludeScope=runtime -DoutputDirectory=target/libs
  cp "$JAR" target/libs/

  rm -rf target/dist
  jpackage \
    --type app-image \
    --name "$APP" \
    --app-version "$APP_VER" \
    --input target/libs \
    --main-jar "$(basename "$JAR")" \
    --main-class com.uniscrcpy.Launcher \
    --java-options "-Xmx1G" \
    --java-options "-XX:ErrorFile=/tmp/uniscrcpy_hs_err_pid%p.log" \
    --dest target/dist
}

package() {
  cd "${srcdir}/${pkgname%-git}"

  local appdir="$pkgdir/opt/uniscrcpy"
  local ICONSET="design/icon/uniscrcpy.iconset"
  mkdir -p "$appdir"
  cp -r target/dist/uniscrcpy/* "$appdir/"

  # 包装启动脚本到 /usr/bin
  mkdir -p "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/uniscrcpy" <<'EOF'
#!/bin/sh
exec /opt/uniscrcpy/bin/uniscrcpy "$@"
EOF
  chmod +x "$pkgdir/usr/bin/uniscrcpy"

  # desktop 文件
  mkdir -p "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/uniscrcpy.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=uniscrcpy
Comment=uniscrcpy scrcpy GUI
Comment[zh_CN]=uniscrcpy手机投屏
Exec=uniscrcpy
Icon=uniscrcpy
Categories=Utility;RemoteAccess;
EOF

  # 安装全部 iconset 到 hicolor
  for f in "$ICONSET"/icon_*.png; do
    local bn
    bn=$(basename "$f")
    if [[ $bn =~ icon_([0-9]+)x[0-9]+(@2x)?\.png ]]; then
      local sz="${BASH_REMATCH[1]}"
      local atx="${BASH_REMATCH[2]}"
      local subdir="${sz}x${sz}"
      [[ $atx == "@2x" ]] && subdir+="@2"
      mkdir -p "$pkgdir/usr/share/icons/hicolor/$subdir/apps"
      cp "$f" "$pkgdir/usr/share/icons/hicolor/$subdir/apps/uniscrcpy.png"
    fi
  done
  install -vDm644 LICENSE -t "$pkgdir/usr/share/licenses/${pkgname%-git}/"
}
