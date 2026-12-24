import os

ENTRY = """Sandalwood & Cardamom — original inspired-by formula (not Le Labo/authentic)
10.00 g concentrate; neat unless marked.
TOP 1.70 g: cardamom EO 0.45, bergamot FCF 0.65, pink pepper EO 0.35, violet leaf absolute 10% in DPG 0.25.
HEART 2.80 g: Hedione 1.10, alpha-isomethyl ionone 0.70, Cashmeran 0.60, clary sage EO 0.40.
BASE 5.50 g: Javanol 1.60, Sandalore 1.20, Iso E Super 1.40, Virginia cedarwood EO 0.60, Ambroxan 0.35, labdanum absolute 0.20, rectified birch tar 10% in DPG 0.15.
Method: weigh base, heart, then top into an amber vial; cap, roll gently, rest 7 days cool/dark, rolling daily. Dilute 1.50 g concentrate + 8.50 g perfumer's alcohol = 10.00 g at 15% EDP. Macerate 3-4 weeks cool/dark, shaking every few days; chill/paper-filter only if cloudy, then bottle.
Patch test: 1 drop on inner elbow, wait 48 h; do not wear if red, itchy or burning. Avoid eyes/broken skin; keep from flames/children; check supplier SDS/IFRA limits before scaling.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
