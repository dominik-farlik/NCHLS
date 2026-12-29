"""Značky látek v inventarizačním listu: zákaz práce pro těhotné a mladistvé, hořlavost.

Pravidla vycházejí z vyhlášky č. 180/2015 Sb. (§ 2 a § 5). Určují se podle třídy a kategorie
nebezpečnosti, ne podle H-vět: některé vlastnosti v DB H-větu navázanou nemají a např. H242
je společná i pro typy, na které se zákaz nevztahuje.
"""

from collections.abc import Iterable
from dataclasses import dataclass

from app.models import Property

# Třída nebezpečnosti -> kategorie; None znamená všechny kategorie dané třídy.
Rules = dict[str, frozenset[str] | None]


@dataclass(frozen=True)
class Marker:
    symbol: str
    color: str
    description: str
    rules: Rules

    def applies_to(self, properties: Iterable[Property]) -> bool:
        for prop in properties:
            if prop.name not in self.rules:
                continue
            categories = self.rules[prop.name]
            if categories is None or prop.category_name in categories:
                return True
        return False


# Zakázáno těhotným i mladistvým
_COMMON: Rules = {
    "Acute Tox.": frozenset({"1", "2", "3"}),  # H300, H301, H310, H311, H330, H331
    "STOT SE": frozenset({"1", "2"}),  # H370, H371
    "Carc.": None,  # H350, H351
    "Muta.": None,  # H340, H341
    "Repr.": None,  # H360, H361
    "Resp. Sens.": None,  # H334
    "Skin Sens.": None,  # H317
    "Expl": None,  # zacházení s výbušninami: § 2 odst. 2 písm. a), § 5 odst. 2 písm. a)
    "Unst. Expl.": None,
}

MARKERS: list[Marker] = [
    Marker(
        "T",
        "#B4235A",
        "zakázáno těhotným ženám (§ 2 vyhlášky č. 180/2015 Sb.)",
        {**_COMMON, "STOT RE": frozenset({"1"})},  # H372
    ),
    Marker(
        "M",
        "#1F4E9E",
        "zakázáno mladistvým (§ 5 vyhlášky č. 180/2015 Sb.)",
        {
            **_COMMON,
            "STOT RE": frozenset({"1", "2"}),  # H372, H373
            "Skin Corr.": None,  # H314
            "Eye Dam.": None,  # H318
            "Asp. Tox.": frozenset({"1"}),  # H304
            "Flam. Liq.": frozenset({"1", "2"}),  # H224, H225
            "Flam. Gas": None,  # H220, H221
            "Aerosol": frozenset({"1"}),  # H222
            "Self-react.": frozenset({"A", "B", "C", "D"}),  # H240, H241, H242
            "Org. Perox.": frozenset({"A", "B"}),  # H240, H241
        },
    ),
    Marker(
        "H",
        "#C2410C",
        "hořlavá látka",
        {
            "Flam. Gas": None,
            "Flam. Liq.": None,
            "Flam. Sol.": None,
            "Aerosol": frozenset({"1", "2"}),  # kategorie 3 hořlavá není
            "Pyr. Liq.": None,
            "Pyr. Sol.": None,
            "Self-heat.": None,
            "Self-react.": None,
            "Org. Perox.": None,
            "Water-react": None,
        },
    ),
]


def markers_for(properties: Iterable[Property]) -> list[Marker]:
    properties = list(properties)
    return [marker for marker in MARKERS if marker.applies_to(properties)]
