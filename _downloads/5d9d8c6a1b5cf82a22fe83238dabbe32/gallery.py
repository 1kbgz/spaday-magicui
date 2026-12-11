"""Browse live examples from the public Magic UI component registry."""

import json
from pathlib import Path
from urllib.parse import quote

from spaday import SetField, element, lit
from spaday.backends.starlette import serve
from spaday.components import Switch

from . import MagicAnimatedList, MagicInteractiveHoverButton, MagicNumberTicker, components, package, registry

styles = Path(__file__).with_name("examples.css").read_text()
title = "Magic UI gallery"
initial_store = {"reading": 12.5, "group": "Components"}
groups = {
    "Components": "number-ticker animated-circular-progress-bar file-tree interactive-hover-button animated-list avatar-circles bento-grid code-comparison dock dotted-map globe hero-video-dialog icon-cloud lens marquee orbiting-circles terminal tweet-card client-tweet-card",
    "Text": "animated-gradient-text animated-shiny-text aurora-text comic-text dia-text-reveal highlighter hyper-text kinetic-text line-shadow-text morphing-text scroll-based-velocity sparkles-text spinning-text text-3d-flip text-animate text-reveal typing-animation video-text word-rotate",
    "Buttons": "animated-theme-toggler confetti cool-mode pulsating-button rainbow-button ripple-button shimmer-button shiny-button",
    "Effects": "animated-beam backlight blur-fade border-beam glare-hover light-rays magic-card neon-gradient-card pixel-image pointer progressive-blur shine-border",
    "Backgrounds": "animated-grid-pattern dither dot-pattern flickering-grid floating-3d-particles glyph-matrix grid-pattern hexagon-pattern interactive-grid-pattern meteors noise-texture particles retro-grid ripple striped-pattern warp-background",
    "Devices": "android iphone safari",
    "Page effects": "scroll-progress smooth-cursor",
}
titles = {entry["name"]: entry["title"] for entry in registry}
route = "data:image/svg+xml," + quote(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 160" width="240" height="160">'
    '<rect width="240" height="160" fill="#17483e"/><path d="M0 120L64 82l47 16 67-61 62-11" fill="none" stroke="#b7ed95" stroke-width="6"/>'
    '<g fill="white"><circle cx="64" cy="82" r="7"/><circle cx="111" cy="98" r="7"/><circle cx="178" cy="37" r="7"/></g></svg>'
)
video = "https://cdn.magicui.design/ocean-small.webm"
message = "The Rochester shipment is ready for dispatch."
tweet = {
    "id_str": "1",
    "text": message,
    "display_text_range": [0, len(message)],
    "entities": {},
    "user": {"name": "Dispatch example", "screen_name": "dispatch", "profile_image_url_https": route},
}
sample_configs = {
    "border-beam": {"borderWidth": 3, "size": 120},
    "shine-border": {"borderWidth": 3, "shineColor": ["#24aa64", "#863bbc"]},
    "animated-beam": {"from": "Origin", "to": "Depot", "curvature": 24},
    "animated-circular-progress-bar": {"value": 68, "gaugePrimaryColor": "#247a55", "gaugeSecondaryColor": "#dce9df"},
    "avatar-circles": {"avatarUrls": [{"imageUrl": route, "profileUrl": "#gallery"}] * 3},
    "bento-grid": {"items": [{"name": "Route 08", "description": "Albany to Rochester", "href": "#gallery", "cta": "View routes"}]},
    "code-comparison": {
        "beforeCode": "count = 124",
        "afterCode": "count = 728",
        "language": "python",
        "filename": "dispatch.py",
        "lightTheme": "github-light",
        "darkTheme": "github-dark",
    },
    "client-tweet-card": {"apiUrl": "data:application/json," + quote(json.dumps({"data": tweet}))},
    "tweet-card": {"tweet": tweet},
    "dock": {"items": ["✉", "☀", "⌘"]},
    "file-tree": {
        "elements": [{"id": "routes", "name": "Routes", "children": [{"id": "alb", "name": "Albany.csv"}, {"id": "roc", "name": "Rochester.csv"}]}],
        "initialExpandedItems": ["routes"],
    },
    "hero-video-dialog": {"thumbnailSrc": route, "thumbnailAlt": "Route map", "videoSrc": video},
    "icon-cloud": {"images": [route] * 8},
    "marquee": {"items": ["Albany", "Buffalo", "Rochester"]},
    "orbiting-circles": {"items": ["●", "◆", "▲"], "radius": 42},
    "terminal": {"lines": ["$ dispatch list", "3 shipments ready"]},
    "dia-text-reveal": {"text": "Next departure"},
    "kinetic-text": {"text": "Departures"},
    "morphing-text": {"texts": ["Albany", "Buffalo"], "className": "text-3xl"},
    "word-rotate": {"words": ["Albany", "Buffalo", "Rochester"]},
    "video-text": {"text": "OCEAN", "src": video},
    "comic-text": {"text": "GO!", "fontSize": 3},
    "text-reveal": {"text": "Deliveries resume at noon.", "className": "h-56"},
    "confetti": {"label": "Launch confetti", "manualstart": True},
    "pointer": {"label": "Move your pointer here"},
    "android": {"src": route, "width": 100, "height": 205},
    "iphone": {"src": route, "style": {"width": "100px"}},
    "safari": {"imageSrc": route, "url": "dispatch.example"},
    "pixel-image": {"src": route},
    "floating-3d-particles": {"color": "#278e66"},
    "light-rays": {"color": "#30865e"},
    "particles": {"color": "#26805b"},
    "dither": {"colors": ["#288560", "#16382c"], "dotSize": 3},
    "dotted-map": {"markers": [{"lat": 42.65, "lng": -73.76, "size": 2}]},
}
text_samples = {
    "animated-gradient-text",
    "animated-shiny-text",
    "aurora-text",
    "highlighter",
    "hyper-text",
    "line-shadow-text",
    "scroll-based-velocity",
    "sparkles-text",
    "spinning-text",
    "text-3d-flip",
    "text-animate",
    "typing-animation",
}
button_samples = {"pulsating-button", "rainbow-button", "ripple-button", "shimmer-button", "shiny-button"}
content_samples = {"magic-card", "warp-background", "backlight", "blur-fade", "neon-gradient-card", "glare-hover", "lens"}


def sample(name):
    if name == "animated-list":
        return MagicAnimatedList(
            element("p", "Received"),
            element("p", "Inspected"),
            MagicInteractiveHoverButton(label="Reset reading").on("click", SetField("reading", lit(12.5))),
            delay=300,
        )
    if name == "number-ticker":
        return MagicNumberTicker(decimalPlaces=1).bind("value", "reading")
    if name == "interactive-hover-button":
        return MagicInteractiveHoverButton(label="Set reading to 24.5").on("click", SetField("reading", lit(24.5)))
    cls = components[name]
    if name in content_samples:
        return cls(element("img", src=route, alt="Shipment route", width=180, height=120))
    if name == "cool-mode":
        return cls(element("button", "Dispatch"))
    if name in text_samples:
        return cls(config={"text": "Next departure"})
    if name in button_samples:
        return cls(config={"text": "Dispatch"})
    return cls(config=sample_configs.get(name, {}))


def group_view(names):
    return element(
        "div",
        *(
            element("section", element("h2", titles[name]), element("div", sample(name), className="preview"), className="sample")
            for name in names.split()
        ),
        className="samples",
    )


page = element(
    "main",
    element("h1", title),
    element(
        "label",
        "Component group ",
        element("select", *(element("option", f"{group} ({len(names.split())})", value=group) for group, names in groups.items())).bind(
            "value", "group", mode="two-way", event="change"
        ),
    ),
    Switch("group", {group: group_view(names) for group, names in groups.items()}),
    id="gallery",
)
app = serve(page, packages=[package], store=initial_store, title=title, styles=[styles])

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8122)
