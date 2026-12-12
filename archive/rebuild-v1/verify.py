"""Data invariants for index.html. Run: python -I verify.py index.html

Checks the ROLES/PROJECTS relationship described in QRD section 4 against the
markup that actually ships. Deliberately dumb string parsing: no dependencies,
no HTML parser, so it runs anywhere Python does.
"""
import re
import sys


def main(path):
    src = open(path, encoding="utf-8").read()

    # Project rows carry data-d; role tabs carry aria-controls="panel-<id>".
    disciplines = re.findall(r'<li class="row" data-d="([^"]+)"', src)
    panels = re.findall(r'id="panel-([^"]+)"', src)
    tabs = re.findall(r'aria-controls="panel-([^"]+)"', src)

    assert disciplines, "no project rows found"
    assert panels, "no role panels found"
    assert panels == tabs, f"panels/tabs mismatch: {panels} vs {tabs}"
    assert len(panels) == 6, f"expected 6 roles, got {len(panels)}"

    unknown = set(disciplines) - set(panels)
    assert not unknown, f"projects use unknown disciplines: {sorted(unknown)}"

    # Filter chips must cover every discipline plus "all".
    chips = re.findall(r'class="chip" data-f="([^"]+)"', src)
    assert chips[0] == "all", f"first chip must be all, got {chips[:1]}"
    assert set(panels) <= set(chips), f"chips miss {sorted(set(panels) - set(chips))}"

    # Each role panel should link to its own filter.
    jumps = set(re.findall(r'data-filter-jump="([^"]+)"', src))
    assert jumps <= set(panels), f"bad filter jumps: {sorted(jumps - set(panels))}"

    # Every anchor target exists.
    hrefs = set(re.findall(r'href="#([^"]+)"', src))
    ids = set(re.findall(r'\bid="([^"]+)"', src))
    dangling = hrefs - ids
    assert not dangling, f"dangling anchors: {sorted(dangling)}"

    # Metadata the QRD promises.
    for needle in ('rel="canonical"', 'property="og:image"', 'application/ld+json',
                   'name="twitter:card"'):
        assert needle in src, f"missing {needle}"

    print(f"OK {len(panels)} roles, {len(disciplines)} projects, {len(chips)} chips, "
          f"{len(hrefs)} anchors checked")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "index.html")
