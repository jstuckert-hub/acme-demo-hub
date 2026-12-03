# Rebuild index.html from template.html + content.py
import json, content
c = {"common_rules": content.COMMON_RULES, "scenarios": content.SCENARIOS}
json.dump(c, open("content.json", "w"))
t = open("template.html").read()
open("index.html", "w").write(t.replace("__CONTENT_JSON__", json.dumps(c).replace("</script>", "<\\/script>")))
print("index.html rebuilt")
