#!/usr/bin/env python3
"""Aplica el perfil MediaTek sobre el código fuente de winlator-app.
Uso: python3 apply_mediatek.py <ruta a winlator-app>"""
import sys
from pathlib import Path

root = Path(sys.argv[1])
java = root / "app/src/main/java/com/winlator/box64"

def patch(path, old, new):
    text = path.read_text(encoding="utf-8")
    if new in text:
        print(f"ya aplicado: {path.name}")
        return
    if old not in text:
        sys.exit(f"ERROR: no encontré el punto de parche en {path}. Upstream cambió.")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    print(f"parcheado: {path.name}")

preset = java / "Box64Preset.java"
patch(preset,
      '    public static final String PERFORMANCE = "PERFORMANCE";\n',
      '    public static final String PERFORMANCE = "PERFORMANCE";\n'
      '    public static final String MEDIATEK = "MEDIATEK";\n')
patch(preset,
      "public static final String DEFAULT = PERFORMANCE;",
      "public static final String DEFAULT = MEDIATEK;")

manager = java / "Box64PresetManager.java"
patch(manager,
      "        else if (id.startsWith(Box64Preset.CUSTOM)) {",
      '''        else if (id.equals(Box64Preset.MEDIATEK)) {
            envVars.put("BOX64_DYNAREC_SAFEFLAGS", "1");
            envVars.put("BOX64_DYNAREC_FASTNAN", "1");
            envVars.put("BOX64_DYNAREC_FASTROUND", "0");
            envVars.put("BOX64_DYNAREC_X87DOUBLE", "1");
            envVars.put("BOX64_DYNAREC_BIGBLOCK", "2");
            envVars.put("BOX64_DYNAREC_STRONGMEM", "0");
            envVars.put("BOX64_DYNAREC_FORWARD", "256");
            envVars.put("BOX64_DYNAREC_CALLRET", "1");
            envVars.put("BOX64_DYNAREC_WAIT", "1");
            envVars.put("BOX64_DYNAREC_NATIVEFLAGS", "1");
            envVars.put("BOX64_DYNAREC_WEAKBARRIER", "2");
        }
        else if (id.startsWith(Box64Preset.CUSTOM)) {''')
patch(manager,
      "        presets.add(new Box64Preset(Box64Preset.PERFORMANCE, context.getString(R.string.performance)));\n",
      "        presets.add(new Box64Preset(Box64Preset.PERFORMANCE, context.getString(R.string.performance)));\n"
      "        presets.add(new Box64Preset(Box64Preset.MEDIATEK, context.getString(R.string.mediatek)));\n")

strings = root / "app/src/main/res/values/strings.xml"
patch(strings,
      '    <string name="performance">Performance</string>',
      '    <string name="performance">Performance</string>\n'
      '    <string name="mediatek">MediaTek</string>')
patch(strings,
      '<string name="app_name">Winlator</string>',
      '<string name="app_name">Winlator MediaTek</string>')
print("Listo.")
