#!/usr/bin/env python3
"""Validate the released aggregates and recreate the four preprint panels."""
import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_OUT = HERE.parents[1] / "figures" / "ssmm-v2-evidence.pdf"


def verify(data):
    f = data["figures"]
    assert data["schema_version"] == 1
    hashes = data["source_fingerprints_sha256"]
    assert hashes and all(re.fullmatch(r"[0-9a-f]{64}", h) for h in hashes.values())
    v = f["vlasov"]
    assert v["horizon_omega_p"] == [2, 5, 10, 20]
    assert v["moment_prefix_by_decay_exponent"] == {"1": [5, 12, 31, 82], "2": [4, 4, 2, 1]}
    g = f["gray_scott"]
    assert (g["trajectories"], g["origins"], g["horizon_stored_frames"]) == (30, 2220, 8)
    curves = g["mean_species_raw_MSE_ratio_by_polynomial_degree"]
    assert all(len(curves[str(p)]) == len(g["noise_percent"]) for p in range(4))
    assert abs(sum(g["clean_degree2_species_MSE_ratios"]) / 2 - curves["2"][0]) < 1e-12
    assert round(curves["2"][1], 2) == 3.19
    l = f["thermal_locality"]
    records = l["records"]
    threshold = l["sparse_threshold"]
    assert len(records) == 25
    assert sum(r["closure_fraction"] <= threshold for r in records) == l["sparse_rows"] == 16
    assert sum(r["closure_fraction"] <= threshold and r["full_over_compact"] > 1 for r in records) == l["sparse_compact_wins"] == 14
    assert sum(r["closure_fraction"] > threshold and r["full_over_compact"] > 1 for r in records) == l["above_threshold_compact_wins"] == 0
    c = f["curtailment"]
    arms = c["arms"]
    assert [round(a["mean_MW"], 3) for a in arms] == [7.321, 8.508, 10.076, 10.581, 10.600, 11.105]
    assert all(a["n_events"] == c["instances"] * c["events_per_instance_per_arm"] == 144000 for a in arms)
    assert all(a["certified_method"] and not a["grid_violations"] and not a["thermal_violations"] for a in arms[:-1])
    assert not arms[-1]["certified_method"] and arms[-1]["grid_violations"] == 46386
    assert round(arms[-1]["grid_violations"] / arms[-1]["n_events"] * 100, 1) == 32.2
    assert round(arms[3]["mean_MW"] - arms[2]["mean_MW"], 2) == .51
    assert round(c["posthoc_fixed_sweep_best"]["mean_MW"], 3) == 10.580
    assert all(round(r["peak_supply_temperature_C"], 2) == 32.78 for r in c["no_lease_fixed_set_failures"])
    s = data["supporting_results"]
    rank = s["shared_decisions"]
    assert rank["certified"] == [34, 182, 626, rank["exact_robust_winners"]]
    assert sum(rank["false_winners"]) == 0 and rank["certified"][-1] == 693
    transport = s["numerics"]["timing_summary"]
    assert transport[-1]["epsilon"] == 1e-4
    assert transport[-1]["generic_pass"] == 0 and transport[-1]["reduced_pass"] == 30
    maps = s["state_map_campaign"]
    assert maps["full_pass"] + maps["partial"] + maps["fail"] == maps["predictions"] == 35
    cross = s["cross_physics"]
    assert sum(r["trajectories"] for r in cross["held_task_rows"]) == cross["distinct_trajectory_IDs"] == 170
    assert sum(r["windows"] for r in cross["held_task_rows"]) == cross["windows"] == 200
    return len(hashes)


def render(data, output, png=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FixedLocator, FuncFormatter

    f = data["figures"]
    blue, orange, teal, gray, ink = "#24649B", "#B55C21", "#278074", "#777777", "#222222"
    plt.rcParams.update({
        "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 9.5,
        "axes.labelsize": 9.5, "axes.titlesize": 10.5, "axes.edgecolor": ink,
        "axes.linewidth": .65, "xtick.labelsize": 8.8, "ytick.labelsize": 8.8,
        "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "pdf.fonttype": 42,
    })
    fig, ax = plt.subplots(2, 2, figsize=(6.78, 3.08))
    fig.subplots_adjust(left=.105, right=.97, bottom=.14, top=.91, wspace=.46, hspace=.85)
    for a in ax.flat:
        a.spines[["right", "top"]].set_visible(False)
        a.set_axisbelow(True)
        a.tick_params(width=.6, length=2.5, pad=2)

    a = ax[0, 0]
    v = f["vlasov"]
    hs = v["horizon_omega_p"]
    for p, color, marker, ls in (("1", orange, "o", "-"), ("2", blue, "s", "--")):
        a.plot(hs, v["moment_prefix_by_decay_exponent"][p], color=color,
               marker=marker, ms=3.6, lw=1.25, ls=ls, label=rf"$p={p}$")
    a.set(title="(a) Vlasov: terminal readout", xlabel=r"Horizon $H\omega_p$",
          ylabel="Moment prefix size", xlim=(1, 21.4), ylim=(.75, 130), yscale="log")
    a.set_xticks(hs)
    a.yaxis.set_major_locator(FixedLocator([1, 3, 10, 30, 100]))
    a.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    a.tick_params(axis="y", which="minor", length=0)
    a.legend(loc="center right", frameon=False, fontsize=8.8, handlelength=1.5, borderpad=.1)
    a.grid(axis="y", color="#DDDDDD", lw=.5)

    a = ax[0, 1]
    g = f["gray_scott"]
    orders = list(range(4))
    for i, (color, marker, ls) in enumerate(((ink, "o", "-"), (blue, "s", "--"), (teal, "D", "-."), (orange, "^", ":"))):
        a.plot(orders, [g["mean_species_raw_MSE_ratio_by_polynomial_degree"][str(p)][i] for p in orders],
               color=color, marker=marker, ls=ls, ms=3.3, lw=1.15, label=f'{g["noise_percent"][i]:g}%')
    a.axhline(1, lw=.75, color=gray, ls=(0, (4, 3)))
    a.set(title="(b) Precision: Gray-Scott", xlabel="Forcing extrapolation order",
          ylabel="MSE / persistence", xlim=(-.1, 3.1), ylim=(.025, 200000), yscale="log")
    a.set_xticks(orders)
    a.set_yticks([.1, 1, 100, 10000], [r"$10^{-1}$", "1", r"$10^2$", r"$10^4$"])
    a.tick_params(axis="y", which="minor", length=0)
    a.legend(loc="upper left", fontsize=8.1, frameon=False, ncol=2,
             handlelength=1.1, handletextpad=.35, columnspacing=.7, borderaxespad=.2)
    a.grid(axis="y", color="#DDDDDD", lw=.5)

    a = ax[1, 0]
    rows = f["thermal_locality"]["records"]
    for mode, marker, label in (("score_only", "o", "Score"), ("winner_only", "s", "Winner")):
        subset = [r for r in rows if r["materialization"] == mode]
        a.scatter([100 * r["closure_fraction"] for r in subset],
                  [r["full_over_compact"] for r in subset], marker=marker,
                  edgecolors=ink, linewidths=.45, s=19,
                  c=[blue if r["full_over_compact"] > 1 else orange for r in subset], label=label)
    a.axhline(1, color=gray, lw=.75, ls=(0, (4, 3)))
    a.set(title="(c) Reuse: V12 thermal grid", xlabel="Realized affected state (%)",
          ylabel="Full / compact latency", xscale="log", yscale="log")
    a.set_xticks([1, 3, 10, 30, 100], ["1", "3", "10", "30", "100"])
    a.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    a.legend(loc="upper right", frameon=False, fontsize=8.1, handletextpad=.3, borderpad=.1)

    a = ax[1, 1]
    arms = list(reversed([r for r in f["curtailment"]["arms"] if r["certified_method"]]))
    for yy, r in enumerate(arms):
        a.barh(yy, r["mean_MW"], height=.54, color=blue, edgecolor=blue, linewidth=.7)
        a.text(r["mean_MW"] + .12, yy, f'{r["mean_MW"]:.2f}', va="center", fontsize=8.1, color=ink)
    a.set(title="(d) Decision: certified curtailment", xlabel="Mean certified curtailment (MW)",
          xlim=(0, 12.2), ylim=(-.55, len(arms)-.45))
    a.set_xticks([0, 5, 10])
    a.set_yticks(range(len(arms)), [r["label"] for r in arms], fontsize=8.2)
    a.tick_params(axis="y", length=0)
    a.spines["left"].set_visible(False)
    a.grid(axis="x", color="#DDDDDD", lw=.5)

    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, metadata={"Title": "SSMM v2: four empirical boundaries"})
    if png:
        fig.savefig(png, dpi=220)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=HERE / "results.json")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--png", type=Path)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.data.read_text())
    count = verify(data)
    print(f"Public table checks passed; {count} original-record fingerprint commitments.")
    if not args.verify_only:
        render(data, args.out, args.png)


if __name__ == "__main__":
    main()
