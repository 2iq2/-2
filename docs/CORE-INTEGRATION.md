# CLAYKO STATION — PS2 core integration

## Current milestone

The existing 0.1.0 APK is an Android/Compose shell. It provides a game-file picker and BIOS picker only. It does not contain a PS2 emulator core and must not be described as playable.

## Selected upstream core

Use the official ARMSX2 project: https://github.com/ARMSX2/ARMSX2

ARMSX2 is a PCSX2-derived PS2 emulator with ARM64 native JIT/recompiler work and Android support. Its Android build lives under `platforms/android`; it is not a small standalone Android library that can be added as one Gradle dependency.

## Integration approach

1. Pin an upstream ARMSX2 commit and build its Android app/core from the complete source tree, including required submodules and shared runtime resources.
2. First establish a reproducible ARM64 debug build using the upstream Android build instructions.
3. Apply CLAYKO package identity (application ID and app label) through supported Gradle properties.
4. Replace/adapt the upstream launcher and navigation to the CLAYKO STATION PS2-inspired interface while preserving the native emulator lifecycle, game library, BIOS import, input, graphics, and audio paths.
5. Keep the emulator's GPL-3.0 and all third-party notices/source obligations intact. Do not copy BIOS dumps or game images into this repository.
6. Test installation, BIOS import, boot to BIOS, and at least one legally dumped game on the target Honor Pad 8 before claiming compatibility.

## Build constraints

The upstream Android project documents an Android Gradle build from `platforms/android` using `./gradlew :app:assembleGithubDebug`. Its Android Gradle configuration currently pins NDK 29.0.14206865 and has native CMake/NDK build requirements. A simple Kotlin-only app build does not validate or include the emulator core.

## Acceptance criteria

- APK contains ARM64 native emulator libraries.
- BIOS selection persists through Android's document-provider permissions.
- A game image can be indexed and booted.
- Touch controls and audio/video work in an actual session.
- No BIOS or copyrighted game content is committed.
- License and source notices are shipped.

Until these criteria are met, status remains **UI shell / core integration pending**.
