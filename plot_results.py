"""Plot the first node death values transcribed from the published thesis."""

import argparse
import csv
from pathlib import Path


def main():
    folder = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nodes", type=int, default=1000, choices=(100, 300, 500, 1000))
    parser.add_argument("--area", type=int, default=100, choices=(100, 300, 500))
    parser.add_argument("--output", type=Path, default=folder / "first-node-death.svg")
    args = parser.parse_args()

    with (folder / "results.csv").open(encoding="utf-8", newline="") as source:
        results = list(csv.DictReader(source))
    result = next(row for row in results if (
        int(row["nodes"]) == args.nodes and int(row["area_side_m"]) == args.area
    ))

    policies = [
        ("LEACH-RLC", int(result["fnd_leach_rlc"]), "#92a5af"),
        ("DQN", int(result["fnd_dqn"]), "#536f83"),
        ("Decision Transformer", int(result["fnd_proposed"]), "#16675e"),
    ]
    maximum = max(rounds for _, rounds, _ in policies)
    rows = []
    for y, (label, rounds, color) in zip((115, 162, 209), policies):
        bar_width = 330 * rounds / maximum
        rows.extend([
            f'<text x="30" y="{y}" font-size="17">{label}</text>',
            f'<rect x="235" y="{y - 16}" width="{bar_width:.2f}" height="20" fill="{color}"/>',
            f'<text x="635" y="{y}" text-anchor="end" font-size="17">{rounds:,}</text>',
        ])

    chart = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 670 252" role="img" aria-labelledby="title details">',
        '<title id="title">First node death</title>',
        '<desc id="details">' + ", ".join(f"{name} {rounds:,} rounds" for name, rounds, _ in policies) + '</desc>',
        '<rect width="670" height="252" rx="12" fill="#f6f8f8"/>',
        '<g font-family="system-ui, sans-serif" fill="#172c39">',
        '<text x="30" y="44" font-size="25" font-weight="700">First node death</text>',
        f'<text x="30" y="70" font-size="15">Rounds · {args.nodes:,} nodes · '
        f'{args.area} × {args.area} m · {result["initial_energy_j"]} J</text>',
        *rows,
        '</g>',
        '</svg>',
    ]
    args.output.write_text("\n".join(chart) + "\n", encoding="utf-8")
    for label, rounds, _ in policies:
        print(f"{label}: {rounds:,} rounds")


if __name__ == "__main__":
    main()
