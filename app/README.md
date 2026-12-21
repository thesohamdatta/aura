# Aura for Android

The Android companion is under development. Its intended role is to connect to the pendant over Bluetooth Low Energy and relay audio for transcription.

## Development status

The [Android host](android/) contains Gradle configuration, Kotlin code, and Android resources.
The [app module](android/app/build.gradle) expects a Flutter project in this directory.
The Flutter manifest and Dart sources are missing from this checkout, so the companion cannot yet be built from these files alone.

[Explore the pendant and backend](../README.MD)
