# Writes the build date to _variables.yml so the footer can show "Last updated".
# Runs automatically before every `quarto render` (see pre-render in _quarto.yml).
import datetime, zoneinfo
d = datetime.datetime.now(zoneinfo.ZoneInfo("Australia/Brisbane")).date()
with open("_variables.yml", "w") as f:
    f.write(f'updated: "{d.day} {d.strftime("%B %Y")}"\n')
