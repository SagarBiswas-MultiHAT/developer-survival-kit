import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Arial", "Liberation Sans", "DejaVu Sans"]
plt.rcParams["svg.fonttype"] = "path"

COLOR_BG = "#FFFFFF"
COLOR_TEAL = "#2A9D9F"
COLOR_GREY = "#BDBDBD"
COLOR_ORANGE = "#DF7A35"
COLOR_GRID = "#E0E0E0"
COLOR_THRESHOLD = "#CCCCCC"
COLOR_DARK = "#222222"

R_TARGET = 70.0
k = -np.log(R_TARGET / 100.0)

def R(t, t0, S):
    return 100.0 * np.exp(-(t - t0) / S)

fig, ax = plt.subplots(figsize=(11.0, 6.2), dpi=300, facecolor=COLOR_BG)
ax.set_facecolor(COLOR_BG)
ax.set_position([0.16, 0.15, 0.79, 0.66])

ax.set_xlim(0, 32.8)
ax.set_ylim(0, 100)
ax.grid(False)

# Bounded grid strictly inside x in [0, 30], y in [0, 100]
for y_val in range(10, 101, 10):
    if y_val == 70:
        ax.plot([0, 30], [y_val, y_val], color=COLOR_THRESHOLD, linewidth=1.0,
                linestyle=(0, (3, 3)), zorder=2)
    else:
        ax.plot([0, 30], [y_val, y_val], color=COLOR_GRID, linewidth=0.9, zorder=1)

for x_val in [5, 10, 15, 20, 25, 30]:
    ax.plot([x_val, x_val], [0, 100], color=COLOR_GRID, linewidth=0.9, zorder=1)

# Spines
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.spines["left"].set_color(COLOR_DARK)
ax.spines["left"].set_linewidth(1.6)
ax.spines["left"].set_bounds(0, 100)
ax.spines["left"].set_capstyle("projecting")
ax.spines["left"].set_zorder(6)

ax.spines["bottom"].set_color(COLOR_DARK)
ax.spines["bottom"].set_linewidth(1.6)
ax.spines["bottom"].set_bounds(0, 30)
ax.spines["bottom"].set_capstyle("projecting")
ax.spines["bottom"].set_zorder(6)

# Ticks
ax.set_yticks(range(0, 101, 10))
ax.set_yticklabels([f"{y}%" for y in range(0, 101, 10)],
                   fontsize=11, fontweight="bold", color=COLOR_DARK)
ax.set_xticks([0, 5, 10, 15, 20, 25, 30])
ax.set_xticklabels(["0", "5", "10", "15", "20", "25", "30"],
                   fontsize=11.5, fontweight="bold", color=COLOR_DARK)
ax.tick_params(axis="both", which="major", direction="out",
               length=5.0, width=1.4, pad=6, colors=COLOR_DARK)

# Axis titles
ax.text(-4.5, 50, "Memory\nretention\n(%)",
        fontsize=11.5, fontweight="bold", color=COLOR_DARK,
        ha="center", va="center", linespacing=1.25, clip_on=False)
ax.text(15.0, -12.5, "Elapsed time (days)",
        fontsize=11.5, fontweight="bold", color=COLOR_DARK,
        ha="center", va="top", clip_on=False)

# Data-space clip box so curves never bleed below y=0 or left of x=0, while extending to x=32.5
clip_box = mpatches.Rectangle((0, 0), 32.8, 100, transform=ax.transData)

# Curves
N = 600
segments = [
    (0, 1, 1, 30),
    (1, 3, 2, 30),
    (3, 7, 4, 30),
    (7, 14, 7, 30),
    (14, 30, 16, 32.5),
]

for t0, t_rev, dt, t_end in segments:
    S = dt / k
    t_a = np.linspace(t0, t_rev, N)
    # Truncate grey tail cleanly once retention drops below 0.25% to avoid grey double-line artifact on X-axis
    t_zero = t0 - S * np.log(0.25 / 100.0)
    t_g_end = min(t_end, t_zero)
    t_g = np.linspace(t_rev, t_g_end, N)

    l_teal, = ax.plot(t_a, R(t_a, t0, S), color=COLOR_TEAL, linewidth=2.5,
                      solid_capstyle="round", zorder=5)
    l_teal.set_clip_path(clip_box)

    cap_g = "butt" if t_g_end < t_end else "round"
    l_grey, = ax.plot(t_g, R(t_g, t0, S), color=COLOR_GREY, linewidth=2.5,
                      solid_capstyle=cap_g, zorder=4)
    l_grey.set_clip_path(clip_box)

# Final long-term curve (t0=30, dt=30)
S5 = 30 / k
t5 = np.linspace(30, 32.5, N)
l5, = ax.plot(t5, R(t5, 30, S5), color=COLOR_TEAL, linewidth=2.5,
              solid_capstyle="round", zorder=5)
l5.set_clip_path(clip_box)

# Vertical dashed review lines
for rx in [1, 3, 7, 14, 30]:
    ax.plot([rx, rx], [70, 100], color=COLOR_TEAL, linewidth=1.9,
            linestyle=(0, (4, 3)), zorder=4, clip_on=False)

# Top orange annotations (tighter cohesive spacing)
ax.text(0, 112.5, "First learned",
        fontsize=11.5, fontweight="bold", color=COLOR_ORANGE,
        ha="center", va="bottom", clip_on=False)
ax.text(15.5, 112.5, "Reviewed (Days 1, 3, 7, 14, 30)",
        fontsize=11.5, fontweight="bold", color=COLOR_ORANGE,
        ha="center", va="bottom", clip_on=False)

def add_orange_arrow(x, y_start, y_end):
    arrow = mpatches.FancyArrowPatch(
        (x, y_start), (x, y_end),
        arrowstyle="-|>,head_length=5.5,head_width=3.2",
        mutation_scale=1.0,
        color=COLOR_ORANGE,
        linewidth=1.3,
        shrinkA=0,
        shrinkB=0,
        zorder=7,
        clip_on=False,
    )
    ax.add_patch(arrow)

add_orange_arrow(0, 110.8, 102.0)
ax.plot([1, 30], [108.8, 108.8], color=COLOR_ORANGE, linewidth=1.3,
        solid_capstyle="projecting", zorder=7, clip_on=False)
for rx in [1, 3, 7, 14, 30]:
    add_orange_arrow(rx, 108.8, 102.0)

# Programmatic verification
fig.canvas.draw()
renderer = fig.canvas.get_renderer()

print("=== Mathematical Verification ===")
for idx, (t0, t_rev, dt, t_end) in enumerate(segments):
    S = dt / k
    r_rev = R(t_rev, t0, S)
    assert abs(r_rev - R_TARGET) < 1e-9, f"Curve {idx} failed target check: {r_rev}"
    print(f"Curve {idx}: t0={t0:2d}, review={t_rev:2d}, S={S:6.2f}d, R(review)={r_rev:.2f}%")

print("\n=== Bounding Box Overlap Check ===")
text_boxes = {}
for txt in ax.texts:
    bb = txt.get_window_extent(renderer=renderer)
    text_boxes[txt.get_text().replace("\n", " ")] = bb
    print(f"Label '{txt.get_text().replace(chr(10), ' ')}': x=[{bb.x0:.1f}, {bb.x1:.1f}], y=[{bb.y0:.1f}, {bb.y1:.1f}]")

# Verify no overlap between any pair of major labels and ticks
tick_boxes = [lbl.get_window_extent(renderer=renderer) for lbl in (ax.get_xticklabels() + ax.get_yticklabels())]
all_boxes = list(text_boxes.items()) + [(f"tick_{i}", b) for i, b in enumerate(tick_boxes)]
overlaps = 0
for i in range(len(all_boxes)):
    for j in range(i + 1, len(all_boxes)):
        if all_boxes[i][1].overlaps(all_boxes[j][1]):
            print(f"OVERLAP DETECTED: {all_boxes[i][0]} <-> {all_boxes[j][0]}")
            overlaps += 1
assert overlaps == 0, f"Found {overlaps} overlapping text boxes"
print("Overlap count: 0 (PASS)")

fig.savefig("test_v2.png", dpi=300, bbox_inches="tight", pad_inches=0.35, facecolor=COLOR_BG)
plt.close(fig)
print("Rendered test_v2.png successfully.")