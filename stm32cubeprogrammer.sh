#!/bin/sh
set -eu

app=/opt/stm32cubeprog
launcher="$app/bin/STM32CubeProgrammer"
tmpdir=

trap '[ -z "$tmpdir" ] || rm -rf "$tmpdir" 2>/dev/null || :' 0

fallback() {
  echo "STM32CubeProgrammer: $1; falling back to original launcher." >&2
  shift
  [ -z "$tmpdir" ] || rm -rf "$tmpdir" 2>/dev/null || :
  exec "$launcher" "$@"
}

# Find system OpenJFX
javafx_lib=$(find /usr/lib/jvm -maxdepth 3 -type f \
  -name javafx.properties -printf '%h\n' 2>/dev/null | sort -V | tail -n 1)

[ -r "$javafx_lib/javafx.controls.jar" ] 2>/dev/null || fallback "System OpenJFX not found" "$@"

# Find default system Java
java_bin=$(command -v java) || fallback "System Java not found" "$@"

java_bin=$(readlink -f "$java_bin") || fallback "System Java unavailable" "$@"

case "$java_bin" in
*/bin/java) java_home=${java_bin%/bin/java} ;;
*) fallback "Invalid Java path" "$@" ;;
esac

cd "$app/bin" || fallback "Cannot enter application directory" "$@"

tmpdir=$(mktemp -d) || fallback "Cannot create temporary directory" "$@"

state="$tmpdir/ready"

if JAVA_HOME="$java_home" JAVAFX_LIB="$javafx_lib" STATE="$state" \
  unshare --user --map-current-user --keep-caps \
  --mount --propagation slave \
  sh -ec '
      mount -n -o bind,ro "$JAVA_HOME" /opt/stm32cubeprog/bin/jre

      java=/opt/stm32cubeprog/bin/jre/bin/java

      # Verify JavaFX
      setpriv --inh-caps=-all --ambient-caps=-all \
        "$java" \
        --enable-native-access=javafx.graphics,ALL-UNNAMED \
        --module-path "$JAVAFX_LIB" \
        --add-modules javafx.controls,javafx.fxml,javafx.web,javafx.swing \
        -version >/dev/null 2>&1

      # Hand over to application
      : > "$STATE"

      exec setpriv --inh-caps=-all --ambient-caps=-all \
        "$java" \
        --enable-native-access=javafx.graphics,ALL-UNNAMED \
        --module-path "$JAVAFX_LIB" \
        --add-modules javafx.controls,javafx.fxml,javafx.web,javafx.swing \
        -jar /opt/stm32cubeprog/bin/STM32CubeProgrammerLauncher "$@" ||
        {
          status=$?
          rm -f "$STATE"
          exit "$status"
        }
    ' sh "$@"; then
  status=0
else
  status=$?
fi

[ -f "$state" ] && exit "$status"

fallback "System Java/OpenJFX startup failed (status $status)" "$@"
