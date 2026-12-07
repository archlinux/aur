#!/bin/sh
exec java --enable-native-access=ALL-UNNAMED \
  -jar /usr/share/java/tasks-org/tasks-org.jar "$@"
