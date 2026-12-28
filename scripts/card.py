"""Builds profile/card-{dark,light}.svg. Live numbers come from the GitHub API."""
import json, os, urllib.request
from html import escape

USER = "muhammadhuraizasghar"

def stats():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return None
    query = """query($u:String!){user(login:$u){followers{totalCount}
      repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC){totalCount nodes{stargazerCount}}
      contributionsCollection{contributionCalendar{totalContributions}}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": {"u": USER}}).encode(),
        {"Authorization": f"bearer {token}"})
    u = json.load(urllib.request.urlopen(req))["data"]["user"]
    repos = u["repositories"]
    return [("Public repos", repos["totalCount"]),
            ("Stars", sum(r["stargazerCount"] for r in repos["nodes"])),
            ("Followers", u["followers"]["totalCount"]),
            ("Contributions (1y)", u["contributionsCollection"]["contributionCalendar"]["totalContributions"])]

ART = ['',
  '                         .',
  '                   .-*===*++=+*-.',
  '                 :***@#**%##*#%#*#-',
  '                :%**#@#*#%##*#%#*#%=:',
  '               .**+++*--=*+++*#+++#+-.',
  '               :#%*+:.....==+#%#*#%**+',
  '               :##=-........:=#***%*+-',
  '               :*#=-:-:::.:-=*%***%*-',
  '               .+%=+*%**+.+**#%#*#%*-',
  '                 *---#+=-.++++#++*#+:',
  '                 =-: . ..--+*#=-=*%=:',
  '                 :-: . ...-+*##++#%',
  '                  ::..  .=+++*#+++*',
  '                  :-=.=====**#%**#:                .',
  '                   :+=:.:=+***%***                 .',
  '                    .%*=:-**+*%***.                .',
  '                   :==+**%##*#%#*##-:              .',
  '                ..:-+...:=+++*#++*#++=+.           .',
  '            ..... :=*=:...---+%#*+#+=-=---=...',
  '      .:......... .-*@*++++++#%#=:=---:..::=----.',
  '     :........... .:+#+++#*++*#+-.=...-.....:::=+:',
  '     ............ .-#@#*#%##*#%+=-=.::=........+*-.',
  '    .... .::..... .-*%***#****%=--=.:-:........#*=:',
  '    ....  .::.... .-*%***#****%---..:-..:-...:-%*++',
  '    ..... ..:..... :*@#**%##*#%::-.:::.-==..--=%***-',
  '   ............... :+#*++#**+*=.:-.-:..=-:.---+=+++*',
  '   ....:=.  ...... :*@#*#%##*#--:.:::.:#=-:+*+-****%',
  '  ....:-=......... :*@***%#**#.-:.=...=#++*#*+-****%']

INFO = [
    ("Role", "AI Engineer"),
    ("Company", "Founder, Grezorea"),
    ("Study", "BS Comp. Math & Data Analytics"),
    ("University", "Air University"),
    "Stack",
    ("Languages", "Python, TypeScript, Rust"),
    ("Backend", "FastAPI, Node.js, PostgreSQL"),
    ("Frontend", "React"),
    ("DevOps", "Docker, GitHub Actions"),
    ("Focus", "Agent verification, grounded RAG"),
    "Contact",
    ("Email", "huraiz@grezorea.com"),
    ("LinkedIn", "muhammadhuraizasghar"),
    ("X", "@mhuraizasghar"),
    "GitHub Stats",
]

THEMES = {"dark": ("#0d1117", "#30363d", "#c9d1d9", "#ffa657", "#39d353"),
          "light": ("#ffffff", "#d0d7de", "#24292f", "#953800", "#1a7f37")}

def render(theme, live):
    bg, border, fg, key, accent = THEMES[theme]
    rows = INFO + [(k, f"{v:,}") for k, v in live or []]
    if not live:
        rows.append(("Stats", "waiting for first run"))
    height = max(70 + len(rows) * 20, 400)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="985" height="{height}" viewBox="0 0 985 {height}" font-family="Consolas,Menlo,monospace" font-size="14">',
           f'<rect x="1" y="1" width="983" height="{height-2}" rx="12" fill="{bg}" stroke="{border}"/>']
    top = (height - len(ART) * 12) // 2
    for i, line in enumerate(ART):
        if line:
            out.append(f'<text x="24" y="{top+i*12+10}" font-size="11" fill="{fg}" textLength="{len(line)*7}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(line)}</text>')
    def rule(y, title):
        out.append(f'<text x="420" y="{y}" fill="{accent}" font-weight="bold">{escape(title)}</text>')
        out.append(f'<line x1="{430+len(title)*8.4:.0f}" y1="{y-4}" x2="955" y2="{y-4}" stroke="{border}"/>')
    rule(34, "huraiz@grezorea")
    for i, row in enumerate(rows):
        y = 58 + i * 20
        if isinstance(row, str):
            rule(y, row)
        else:
            k, v = row
            v = str(v)
            dots = "." * max(2, 60 - len(k) - len(v))
            out.append(f'<text x="420" y="{y}" fill="{fg}" textLength="535" xml:space="preserve"><tspan fill="{key}">{escape(k)}</tspan>: <tspan fill="{border}">{dots}</tspan> {escape(v)}</text>')
    return "\n".join(out + ["</svg>"])

live = stats()
os.makedirs("profile", exist_ok=True)
for theme in THEMES:
    with open(f"profile/card-{theme}.svg", "w") as f:
        f.write(render(theme, live))
