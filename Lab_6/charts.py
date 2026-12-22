from html import escape
from data import ROOT

COLORS = ["#166b88", "#ec9555", "#6f59a5", "#289477", "#c45065"]
LEVELS = {"продвинутый": "#bd4050", "средний": "#bc700e", "начальный": "#288062"}


def pie_chart(types):
    if not types:
        return "<p>Нет тренировок</p>"
    start = 0
    sectors = []
    labels = []
    for i, (name, row) in enumerate(types.items()):
        color = COLORS[i % len(COLORS)]
        end = start + row["percent"]
        sectors.append(f"{color} {start}% {end}%")
        labels.append(f'<p><b style="color:{color}">●</b> {escape(name)} '
                      f'— {row["count"]} ({row["percent"]:.1f}%)</p>')
        start = end
    gradient = ", ".join(sectors)
    return (f'<div class="pie" style="background:conic-gradient({gradient})"></div>'
            + "".join(labels))


def bars(rows):
    maximum = max((value for name, value, color in rows), default=0) or 1
    result = ""
    for name, value, color in rows:
        label = f"{value:.2f}" if isinstance(value, float) else str(value)
        result += (f'<div class="row"><span>{escape(name)}</span>'
                   f'<i style="width:{100 * value / maximum}%;background:{color}"></i>'
                   f'<strong>{label}</strong></div>')
    return result


def save_charts(activity, types):
    counts = [(r["name"], r["count"], COLORS[0]) for r in activity]
    rates = [(name, row["rate"], COLORS[2]) for name, row in types.items()]
    calories = [(r["name"], r["calories"], LEVELS[r["level"]]) for r in activity]
    rates.sort(key=lambda item: item[1], reverse=True)
    calories.sort(key=lambda item: item[1], reverse=True)
    legend = " · ".join(f'<b style="color:{c}">{level}</b>' for level, c in LEVELS.items())
    page = """<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Анализ тренировок</title>
<style>
body{font:16px Arial;background:#eef3f6;color:#18354a;margin:4% auto;width:92%;max-width:1180px}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(440px,100%),1fr));gap:18px}
section{background:white;padding:22px;border-radius:14px}
h2{font-size:19px;margin:0 0 22px}.pie{width:190px;aspect-ratio:1;border-radius:50%;margin:auto}
.row{display:grid;grid-template-columns:30% 1fr 54px;align-items:center;gap:8px;margin:12px 0}
i{height:18px;border-radius:3px}strong{text-align:right}span{overflow-wrap:anywhere}
</style><h1>Анализ тренировок</h1><main>"""
    page += f"""
<section><h2>Типы тренировок</h2>{pie_chart(types)}</section>
<section><h2>Активность, число тренировок</h2>{bars(counts)}</section>
<section><h2>Эффективность, ккал/мин</h2>{bars(rates)}</section>
<section><h2>Расход энергии, ккал</h2>{legend}{bars(calories)}</section>
</main></html>"""
    path = ROOT / "charts.html"
    path.write_text(page, encoding="utf-8")
    return path
