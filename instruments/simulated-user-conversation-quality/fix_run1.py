import pathlib, json

p = pathlib.Path("metric-forge-runs/humanbot-strategy-quality/validity/run1.json")
content = p.read_text(encoding="utf-8")
# Remove invalid \' escape sequences in JSON strings (single quotes don't need escaping)
fixed = content.replace("\\'", "'")
p.write_text(fixed, encoding="utf-8")
# Validate
try:
    json.loads(fixed)
    print("run1 fixed and valid JSON")
except json.JSONDecodeError as e:
    print(f"Still invalid: {e}")
