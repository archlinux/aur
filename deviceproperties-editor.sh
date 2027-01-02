#!/usr/bin/env sh

# Check if we have openjdk21 installed
if [ -d /usr/lib/jvm/java-21-openjdk ]; then
  export JAVA_HOME="/usr/lib/jvm/java-21-openjdk"
  export PATH="${JAVA_HOME}/bin/:$PATH"
  cd /opt/DataExplorer
  ./DevicePropertiesEditor "$@"
else
  echo "You do not seem to have java-runtime-openjdk=21 installed."
  exit 1
fi
