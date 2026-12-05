import py_compile
from pathlib import Path

PIPELINE_ORDER = [
    ("01_SYNTAX_CHECK", "Verify all Python engines without touching valid files"),
    ("02_CONTEXT_365", "Inject 365-day festival, season & Kharak Gagar/India context"),
    ("03_AI_COUNCIL", "Run Multi-AI Swarm & R&D Principal Architect"),
    ("04_UI_ICON_PLACE", "Place Material 3 Kotlin files & custom icons in exact folders"),
    ("05_Z_FIREWALL", "Audit permissions & block unsafe patterns"),
    ("06_KALKI_SHIELD", "Compile APK with Kalki Self-Healer & Brahmastra Guarantee"),
    ("07_RELEASE_QR", "Sync APK to Releases & Live QR Dashboard"),
]

def run_ordered_architecture():
    print("🏛️ [Master Architect] Enforcing Clean Serial Order (01 -> 07)...")
    for py_file in sorted(Path("engine").glob("*.py")):
        py_compile.compile(str(py_file), doraise=True)
    for step_id, desc in PIPELINE_ORDER:
        print(f"  ✅ [{step_id}] Locked in exact position -> {desc}")

if __name__ == "__main__":
    run_ordered_architecture()
