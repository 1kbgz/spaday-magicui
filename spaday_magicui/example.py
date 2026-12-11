"""Toggle between daily and weekly shipment totals."""

from pathlib import Path

from spaday import SetField, cond, element, field, lit, not_
from spaday.backends.starlette import serve

from . import MagicAnimatedList, MagicInteractiveHoverButton, MagicNumberTicker, package

title = "Dispatch board"
initial_store = {"week": False}
styles = Path(__file__).with_name("examples.css").read_text()
page = element(
    "main",
    element("h1", title),
    element("h2").compute("textContent", cond(field("week"), lit("Shipments this week"), lit("Shipments today"))),
    element("p", MagicNumberTicker().compute("value", cond(field("week"), lit(728), lit(124)))),
    MagicInteractiveHoverButton()
    .compute("label", cond(field("week"), lit("Show today"), lit("Show week")))
    .on("click", SetField("week", not_(field("week")))),
    element("h2", "Recent departures"),
    MagicAnimatedList(*(element("article", text) for text in ("08:15 · Albany", "09:30 · Buffalo", "10:45 · Rochester")), delay=450),
)
app = serve(page, packages=[package], store=initial_store, title=title, styles=[styles])

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8121)
