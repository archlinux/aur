#!/bin/sh
# Runs BugHex with the system's default Java (archlinux-java). The AI searches deeply recursive positions, hence the larger stack.
exec /usr/lib/jvm/default-runtime/bin/java -Xss8m -jar /usr/share/java/bughex/bughex.jar "$@"
