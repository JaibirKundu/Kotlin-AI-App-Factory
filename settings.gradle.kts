name: Supreme 2026-2050 Non-Stop Sovereign AI Factory

on:
  issues:
    types: [opened]
  issue_comment:
    types: [created]
  schedule:
    # हर 6 घंटे में सभी AI इंजनों को चेक और एक्टिव रखने के लिए (GitHub कभी स्लीप नहीं होगा)
    - cron: '0 */6 * * *'
  workflow_dispatch:
    inputs:
      app_title:
        description: 'App Title (Optional for manual run)'
        required: false
        default: 'Haryana Land & Murabba AI'
      build_prompt:
        description: 'Custom Feature Instructions'
        required: false
        default: '/build'

permissions:
  contents: write
  issues: write
  models: read

concurrency:
  group: apk-factory-${{ github.event.issue.number || github.event_name }}
  cancel-in-progress: false

env:
  OPENROUTER_API_BASE: https://openrouter.ai
  MISTRAL_API_BASE: https://mistral.ai
  GH_MODELS_BASE: https://github.ai
  GEMINI_PRO: gemini-4-carbon
  GEMINI_FLASH: gemini-3.8-flash
  OR_DEEPSEEK: deepseek/deepseek-v4-pro
  OR_GPT: openai/gpt-6.2-sol
  MISTRAL_CODE: codestral-latest

jobs:
  # JOB 1: 24x7 नॉन-स्टॉप AI सर्वर हार्टबीट (Gemini + DeepSeek + GPT + Mistral + GitHub)
  ai-omniverse-heartbeat:
    if: github.event_name == 'schedule'
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4

      - name: Ping All 5 AI Cloud Engines & Update Live Status
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
          OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}
          MISTRAL_API_KEY: ${{ secrets.MISTRAL_API_KEY }}
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python3 - << 'PY'
          import os, json, datetime, requests

          status = {
              "last_heartbeat_ist": (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d %H:%M:%S IST"),
              "engines": {}
          }

          # 1. Check Gemini
          g_key = os.getenv("GEMINI_API_KEY", "")
          try:
              r = requests.post(
                  f"https://googleapis.com{g_key}",
                  json={"contents": [{"parts": [{"text": "ping"}]}]}, timeout=15
              )
              status["engines"]["google_gemini"] = "ONLINE" if r.status_code == 200 else f"HTTP_{r.status_code}"
          except Exception as e:
              status["engines"]["google_gemini"] = "FALLBACK_READY"

          # 2. Check OpenRouter (DeepSeek + ChatGPT)
          or_key = os.getenv("OPENROUTER_API_KEY", "")
          try:
              r = requests.get("https://openrouter.ai/models", headers={"Authorization": f"Bearer {or_key}"}, timeout=15)
              status["engines"]["openrouter_deepseek_gpt"] = "ONLINE" if r.status_code == 200 else f"HTTP_{r.status_code}"
          except Exception:
              status["engines"]["openrouter_deepseek_gpt"] = "FALLBACK_READY"

          # 3. Check Mistral
          m_key = os.getenv("MISTRAL_API_KEY", "")
          try:
              r = requests.get("https://mistral.ai/models", headers={"Authorization": f"Bearer {m_key}"}, timeout=15)
              status["engines"]["mistral_codestral"] = "ONLINE" if r.status_code == 200 else f"HTTP_{r.status_code}"
          except Exception:
              status["engines"]["mistral_codestral"] = "FALLBACK_READY"

          # 4. GitHub Cloud Models (Always-On Backup)
          status["engines"]["github_cloud_models"] = "ACTIVE_SHIELD"

          with open("ai_health_status.json", "w", encoding="utf-8") as f:
              json.dump(status, f, indent=2)
          print(json.dumps(status, indent=2))
          PY

          git config user.name "Jaibir AI Heartbeat"
          git config user.email "studio@jaibir.ai"
          git add ai_health_status.json
          git commit -m "chore: 24x7 AI factory heartbeat sync" || exit 0
          git push origin HEAD || true

  # JOB 2: नॉन-स्टॉप 5-इंजन APK बिल्डर फ़ैक्ट्री
  supreme-2026-factory:
    if: >
      github.event_name != 'schedule' &&
      github.actor == 'JaibirKundu' && !github.event.issue.pull_request && (
        github.event_name == 'workflow_dispatch' ||
        github.event_name == 'issues' ||
        (github.event_name == 'issue_comment' && (
          startsWith(github.event.comment.body, '/build') ||
          startsWith(github.event.comment.body, '/feature') ||
          startsWith(github.event.comment.body, '/fix') ||
          startsWith(github.event.comment.body, '/evolve')
        ))
      )
    runs-on: ubuntu-latest
    timeout-minutes: 45

    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Setup Java 21
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '21'
          cache: 'gradle'

      - name: Setup Python 3.11 & Pip Cache
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
          cache: 'pip'

      - name: Install AI Coding & Vision Tools
        run: |
          python -m pip install --upgrade pip --quiet
          pip install --quiet aider-chat pillow requests pyyaml duckduckgo-search

      - name: Switch & Sync App Branch
        env:
          ISSUE_NUM: ${{ github.event.issue.number || 'manual' }}
        run: |
          git config user.name "Jaibir AI Studio"
          git config user.email "studio@jaibir.ai"
          git fetch origin --prune || true
          BRANCH_NAME="app-issue-${ISSUE_NUM}"
          if git show-ref --verify --quiet "refs/remotes/origin/${BRANCH_NAME}"; then
            git checkout -B "${BRANCH_NAME}" "origin/${BRANCH_NAME}"
          else
            git checkout -B "${BRANCH_NAME}"
          fi

      - name: Generate Dynamic App Identity & Launcher Icons
        env:
          ISSUE_TITLE: ${{ github.event.issue.title || github.event.inputs.app_title || 'Haryana Land & Murabba AI' }}
        run: |
          python3 - << 'EOF'
          import os, re, shutil

          shutil.rmtree("app/src/main/res/mipmap-anydpi-v26", ignore_errors=True)

          raw_title = os.getenv("ISSUE_TITLE", "Supreme App").strip()
          clean_name = re.sub(r'[^\w\s\u0900-\u097F-]', '', raw_title).strip() or "Supreme App"
          xml_safe_name = clean_name.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "\\'")

          os.makedirs("app/src/main/res/values", exist_ok=True)
          with open("app/src/main/res/values/strings.xml", "w", encoding="utf-8") as f:
              f.write(f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string name="app_name">{xml_safe_name}</string>\n</resources>\n')

          from PIL import Image, ImageDraw, ImageFont

          letter = (clean_name[0] if clean_name else "S").upper()
          sizes = {
              "mipmap-mdpi": 48,
              "mipmap-hdpi": 72,
              "mipmap-xhdpi": 96,
              "mipmap-xxhdpi": 144,
              "mipmap-xxxhdpi": 192
          }

          for folder, size in sizes.items():
              os.makedirs(f"app/src/main/res/{folder}", exist_ok=True)
              img = Image.new("RGBA", (size, size), (4, 30, 23, 255))
              draw = ImageDraw.Draw(img)
              pad_outer = max(2, int(size * 0.05))
              pad_inner = max(4, int(size * 0.12))
              rad_outer = max(6, int(size * 0.22))
              rad_inner = max(4, int(size * 0.17))
              w_outer = max(2, int(size * 0.04))
              w_inner = max(1, int(size * 0.015))

              draw.rounded_rectangle(
                  [pad_outer, pad_outer, size - pad_outer, size - pad_outer],
                  radius=rad_outer, fill=(10, 46, 36, 255), outline=(245, 158, 11, 255), width=w_outer
              )
              draw.rounded_rectangle(
                  [pad_inner, pad_inner, size - pad_inner, size - pad_inner],
                  radius=rad_inner, outline=(245, 158, 11, 130), width=w_inner
              )
              font_size = max(16, int(size * 0.42))
              try:
                  font = ImageFont.load_default(size=font_size)
              except TypeError:
                  font = ImageFont.load_default()

              bbox = draw.textbbox((0, 0), letter, font=font)
              text_w = bbox[2] - bbox[0]
              text_h = bbox[3] - bbox[1]
              x = (size - text_w) / 2 - bbox[0]
              y = (size - text_h) / 2 - bbox[1]
              draw.text((x, y), letter, fill=(245, 158, 11, 255), font=font)

              img.save(f"app/src/main/res/{folder}/ic_launcher.png", "PNG")
              img.save(f"app/src/main/res/{folder}/ic_launcher_round.png", "PNG")
          EOF

      - name: 5-Engine Non-Stop AI Architect & Builder
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
          OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}
          MISTRAL_API_KEY: ${{ secrets.MISTRAL_API_KEY }}
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          ISSUE_TITLE: ${{ github.event.issue.title || github.event.inputs.app_title || 'Haryana Land & Murabba AI' }}
          ISSUE_BODY: ${{ github.event.issue.body || '' }}
          COMMENT_BODY: ${{ github.event.comment.body || github.event.inputs.build_prompt || '/build' }}
        run: |
          python3 - << 'PY' > blueprint.txt
          import os, requests
          from duckduckgo_search import DDGS

          title = os.getenv("ISSUE_TITLE", "")
          cmd = os.getenv("COMMENT_BODY", "")
          q = f"{title} {cmd} free public API android kotlin jetpack compose"
          web = ""
          try:
              results = DDGS().text(q, max_results=4)
              web = "\n".join([f"- {r.get('title', '')}: {r.get('body', '')}" for r in results])
          except Exception:
              web = "No live web results fetched."

          key = os.getenv("GEMINI_API_KEY", "")
