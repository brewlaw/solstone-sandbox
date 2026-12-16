with open("app.py", "r", encoding="utf-8") as f:
    src = f.read()

bad_block = '''            reply_text = (
                f"**Concept searched:** Self-distribution & wholesale fulfillment

"
                f"**Short answer:** No. Nonresident manufacturer license holders may solicit orders directly from "
                f"Colorado retailers, but fulfillment and delivery must go through a licensed in-state Colorado "
                f"wholesaler rather than direct self-distribution to retailers.

"
                f"*Active scope: {scope_str} | Entity: {st.session_state.current_company}*"
            )'''

good_block = '''            reply_text = (
                "**Concept searched:** Self-distribution & wholesale fulfillment\\n\\n"
                "**Short answer:** No. Nonresident manufacturer license holders may solicit orders directly from "
                "Colorado retailers, but fulfillment and delivery must go through a licensed in-state Colorado "
                "wholesaler rather than direct self-distribution to retailers.\\n\\n"
                f"*Active scope: {scope_str} | Entity: {st.session_state.current_company}*"
            )'''

assert bad_block in src, "Expected bad_block not found"
fixed_src = src.replace(bad_block, good_block, 1)

compile(fixed_src, "app.py", "exec")
with open("app.py", "w", encoding="utf-8") as f:
    f.write(fixed_src)

for i, line in enumerate(fixed_src.splitlines(), start=1):
    if "Concept searched:" in line or "reply_text =" in line:
        print(f"Line {i}: {line}")
print("Compiled cleanly! Total lines:", len(fixed_src.splitlines()))
