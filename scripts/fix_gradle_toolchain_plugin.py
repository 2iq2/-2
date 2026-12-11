from pathlib import Path

settings = Path("upstream/ARMSX2/platforms/android/settings.gradle.kts")
source = settings.read_text(encoding="utf-8")
plugin_block = """plugins {
    id("org.gradle.toolchains.foojay-resolver-convention") version "1.0.0"
}
"""
if source.count(plugin_block) != 1:
    raise SystemExit("Expected the Foojay toolchain plugin block exactly once")
settings.write_text(source.replace(plugin_block, "", 1), encoding="utf-8")
print("Removed optional Foojay auto-provisioner; CI supplies JDK 17 explicitly.")
