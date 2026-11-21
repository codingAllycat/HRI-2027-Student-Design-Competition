# Jay St-MetroTech R platform: layout data (edit this file, then run draw_platform.py)
#
# Coordinate system (unit = 1 floor tile, see UNIT_MM):
#   x = distance from the LEFT end of the platform (sketch row 3, left red line) -> right end
#   y = distance from the Court St-side (top) platform edge -> DeKalb-side (bottom) edge
# Sketch rows were joined at the red lines:
#   row 3 (bottom of page) = x 0 ~ 46.9, row 2 = x 46.9 ~ 88.3, row 1 (top of page) = x 88.3 ~ 133.5
# Values without a written measurement were ESTIMATED from the sketch (about 21.7 px = 1 unit,
# calibrated from the "6" and "4" measurements in row 1). Replace them with real numbers when known.

UNIT_MM = 280 * 4        # size of one tile (mm). user 19:41 ET: 1 tile = 280 x 4 mm = 1120 mm
STAIR_LENGTH = 6         # user: one stair is 6 units long by default
COLUMN_SPACING = 4       # user: default left-right distance between column pairs
# Chain measured by the user (left -> right, edge to edge):
# escalator right end -(10)- bin -(3)- info board(1 long) -(1.5)- bench(4 long) -(4)- pair NARROW_START
# user 19:00 ET: between the hatched pair at 0.1 and the escalator pair, single columns stand in the CENTER,
# 1 apart from each other and 1 from the pairs on both sides (gap = edge to edge). Count = 4 (sketch).
CENTER_RUN_N = 4
CENTER_PITCH = 1 + 1 / 3   # 1 gap + column size (1/3)
ESC0_X1 = 0.1 - 1 / 6 + 1   # right end of the escalator left of the center columns (first center column - 3)
CENTER_RUN_X0 = ESC0_X1 + 3 + 1 / 6   # center of the first center column
ESC1_PAIR_X = CENTER_RUN_X0 + CENTER_RUN_N * CENTER_PITCH   # last center column + 1 gap
ESC1_X0 = ESC1_PAIR_X + 0.9      # escalator starts just right of that pair (sketch gap)
ESC1_X1 = ESC1_X0 + 12   # user: this escalator is 12 long
BIN_D = 2 / 3
NARROW_START = ESC1_X1 + 10 + BIN_D + 3 + 1.0 + 1.5 + 4 + 4   # = 40.67
NARROW_SPACING = 5       # user: pairs are 5 apart in this stretch
LEFT_BENCH_X1 = NARROW_START - 4     # user: 4 from pair NARROW_START to the bench's right end; board is 1.5 left of the bench
WIDE_START = NARROW_START + 3 + 2 * NARROW_SPACING   # = 47.0
WIDE_SPACING = 6         # user: pairs are 6 apart in this stretch
# user 19:16 ET: stair A (at WIDE_START) | 4 pairs 6 apart | stair B; never squeeze columns out, lengthen the platform instead
WIDE_STAIR_A_X0 = WIDE_START
WIDE_STAIR_B_X0 = WIDE_STAIR_A_X0 + STAIR_LENGTH + 5 * WIDE_SPACING   # user 20:14 ET: removed one pair, everything right pulled in by 6
CONFIRMED_START = WIDE_STAIR_B_X0 + STAIR_LENGTH + 2.9   # = 70.7, pair left of the Lawrence-stair bench
LAWRENCE_STAIR_X0 = CONFIRMED_START + 2 * COLUMN_SPACING   # left end of the Lawrence St stair
BRIDGE_STAIR_X0 = LAWRENCE_STAIR_X0 + STAIR_LENGTH + 3 * COLUMN_SPACING  # = 84.5 (pairs 4 apart between the two stairs)
#                        # left end of the Bridge St stair
RUN_START = BRIDGE_STAIR_X0 + 6 + 3 * COLUMN_SPACING   # = 105.4, pair right of the info board
RIGHT_STAIR_X0 = RUN_START + 5 * COLUMN_SPACING   # left end of the rightmost stair
PLATFORM_LENGTH = RIGHT_STAIR_X0 + 6 + 5 * COLUMN_SPACING  # right (east) end: last pair + 4 ("4" in sketch)
CONFIRMED_FROM_X = CONFIRMED_START   # user 2026-11-20 18:55 ET: from the pair left of the Lawrence-stair bench to the right end is correct
ESC0_X0 = ESC0_X1 - 12
# user 19:02 ET: left of ESC0 there are 4 more center columns, all gaps 1 (also to ESC0 and, assumed, to the stair)
LEFT_CENTER_COLS = [ESC0_X0 - 1 - 1 / 6 - k * CENTER_PITCH for k in range(4)]
LEFT_SHIFT = (LEFT_CENTER_COLS[-1] - 1 / 6 - 4) - (-8.5)   # left-end group: its stair ends 4 left of the last center column (user)
LEFT_STAIR_X0 = -14.5 + LEFT_SHIFT
LEFT_ESC_X1 = LEFT_STAIR_X0 - 6   # user 19:08 ET: about 6 between the left-end escalator and the stair
LEFT_ESC_X0 = LEFT_ESC_X1 - 12     # user 19:05 ET: same length as the other escalators (12)
PLATFORM_START = LEFT_ESC_X0 - 0.4  # narrow escalator sits at the very left end, under the elevator
                         # attached to the LEFT of row 3 (user, 2026-11-20). Exact end position is a guess.
# Cross-section (Court St edge -> DeKalb edge), user measurements 2026-11-20:
#   yellow strip | 0.5 | column | gap 4/3 | column | 0.5 | yellow strip
#   white area between the two yellow strips = 3  ->  column side = (3 - 2*0.5 - 4/3) / 2 = 1/3
YELLOW_MM = 8 / 3 * 280            # yellow safety strip on each edge (user: 8/3 x 280 mm)
YELLOW_DRAW_SCALE = 2 / 3          # user 2026-11-20: draw the yellow strip at ~2/3 thickness (looked too thick)
YELLOW_W = YELLOW_MM / 280 * YELLOW_DRAW_SCALE   # in units; drawing kept exactly as confirmed (independent of UNIT_MM)
WHITE_WIDTH = 3                    # white area between the yellow strips (user: 3)
YELLOW_TO_COLUMN = 0.5             # yellow strip -> column face (user: 0.5)
COLUMN_GAP = 4 / 3                 # clear gap between the two column rows (user: 4/3)
COLUMN_SIZE = (WHITE_WIDTH - 2 * YELLOW_TO_COLUMN - COLUMN_GAP) / 2   # = 1/3
ROW_TOP_Y = YELLOW_W + YELLOW_TO_COLUMN + COLUMN_SIZE / 2      # Court St-side column row (center)
ROW_BOTTOM_Y = ROW_TOP_Y + COLUMN_SIZE + COLUMN_GAP           # DeKalb-side column row (center)
PLATFORM_WIDTH = 2 * YELLOW_W + WHITE_WIDTH
CENTER_Y = (ROW_TOP_Y + ROW_BOTTOM_Y) / 2

# Columns come in PAIRS: one on the Court St side and one on the DeKalb side at the same x (user, 2026-11-20).
# (x, top_hatched?, bottom_hatched?)   hatched = drawn with diagonal lines in the sketch (meaning unknown)
COLUMN_PAIRS = [
    (ESC1_PAIR_X, False, False),   # pair at the escalator's left end
    # user 18:57 ET: NARROW_START -(3)- pair -(5)- pair -(5)- WIDE_START
    (NARROW_START, False, False),
    (NARROW_START + 3, False, False),
    (NARROW_START + 3 + NARROW_SPACING, False, False),
    # user 18:55 ET: from the pair at WIDE_START, pairs are 6 apart (5 pairs); then 2.9 to the confirmed part
    (WIDE_STAIR_A_X0, False, False), (WIDE_STAIR_A_X0 + STAIR_LENGTH, False, False),   # stair A ends
    *[(WIDE_STAIR_A_X0 + STAIR_LENGTH + k * WIDE_SPACING, False, False) for k in range(1, 5)],   # pairs 6 apart (user 20:14 ET: one pair removed)
    (WIDE_STAIR_B_X0, False, False), (WIDE_STAIR_B_X0 + STAIR_LENGTH, False, False),   # stair B ends
    (CONFIRMED_START, False, False),
    # user: right-to-left = Lawrence stair | pair | bin | pair | bench | pair (4 apart)
    (LAWRENCE_STAIR_X0 - COLUMN_SPACING, False, False),
    # Lawrence St stair: pairs only at its left and right ends (user)
    (LAWRENCE_STAIR_X0, False, False),
    (LAWRENCE_STAIR_X0 + STAIR_LENGTH, False, False),
    (LAWRENCE_STAIR_X0 + STAIR_LENGTH + COLUMN_SPACING, False, False),
    (BRIDGE_STAIR_X0 - COLUMN_SPACING, False, False),   # 4 left of the Bridge St stair (was 83.8)
    # Bridge St stair: pairs only at its left and right ends (user); its middle pair moved next to the info board
    (BRIDGE_STAIR_X0, True, True),
    (BRIDGE_STAIR_X0 + STAIR_LENGTH, False, False),
    (BRIDGE_STAIR_X0 + STAIR_LENGTH + COLUMN_SPACING, False, False),
    (BRIDGE_STAIR_X0 + STAIR_LENGTH + 2 * COLUMN_SPACING, False, False),   # pair left of the info board
    # 2026-11-20 18:43 ET user: pairs here are 4 apart too (no pair removed; right part pushed right)
    (RUN_START, False, False),             # pair right of the info board
    (RUN_START + COLUMN_SPACING, False, False),
    (RUN_START + 2 * COLUMN_SPACING, False, False),
    (RUN_START + 3 * COLUMN_SPACING, False, False),
    (RUN_START + 4 * COLUMN_SPACING, False, False),
    (RIGHT_STAIR_X0, True, True),          # hatched pair where the right stair starts
    # from the stair-end pair to the right end, pairs are 4 apart
    (RIGHT_STAIR_X0 + 6, False, False),
    (RIGHT_STAIR_X0 + 6 + COLUMN_SPACING, True, False),
    (RIGHT_STAIR_X0 + 6 + 2 * COLUMN_SPACING, True, False),
    (RIGHT_STAIR_X0 + 6 + 3 * COLUMN_SPACING, True, False),
    (RIGHT_STAIR_X0 + 6 + 4 * COLUMN_SPACING, True, True),
]
# Single columns standing alone in the middle of the platform: (x)
SINGLE_COLUMNS = [CENTER_RUN_X0 + k * CENTER_PITCH for k in range(CENTER_RUN_N)] + LEFT_CENTER_COLS   # lower band of sketch row 3 (left end); centered = assumption

# Trash bins: (x, y). Diameter 2/3 unit (from sketch).
BIN_DIAMETER = 2 / 3
BINS = [(ESC1_X1 + 10 + BIN_D / 2, CENTER_Y)   # user: 10 right of the escalator, 3 left of the info board (edge to edge)
       , (LAWRENCE_STAIR_X0 - COLUMN_SPACING / 2, CENTER_Y), (LAWRENCE_STAIR_X0 + STAIR_LENGTH + COLUMN_SPACING / 2, CENTER_Y), (BRIDGE_STAIR_X0 - COLUMN_SPACING / 2, CENTER_Y), (RUN_START + COLUMN_SPACING / 2, CENTER_Y)]   # last bin: centered between the first two pairs of this run

# Benches: (x_start, x_end, y_center, depth, facing). Each bench is split into SEATS_PER_BENCH seats.
#   facing = "down" (people sit looking toward the DeKalb side), "up", or None
SEATS_PER_BENCH = 6   # user: one bench seats 6 people
BENCH_DEPTH = 0.8
BENCH_LENGTH = 4     # user: bench is 4 units wide (6 seats)
BENCH_DRAW_LENGTH = BENCH_LENGTH - COLUMN_SIZE - 0.3   # drawn a bit shorter so it doesn't touch the columns (user)
BENCH_TOP_ALIGNED_Y = ROW_TOP_Y - COLUMN_SIZE / 2 + BENCH_DEPTH / 2   # bench top edge = top column's top edge (user)
BENCH_BOTTOM_ALIGNED_Y = ROW_BOTTOM_Y + COLUMN_SIZE / 2 - BENCH_DEPTH / 2   # bench bottom edge = bottom column's bottom edge
BENCHES = [
    (LEFT_BENCH_X1 - BENCH_LENGTH, LEFT_BENCH_X1, BENCH_BOTTOM_ALIGNED_Y, BENCH_DEPTH, "up"),   # user: right end 4 left of pair NARROW_START; bottom edge = bottom column bottom edge; faces up
    (LAWRENCE_STAIR_X0 - 1.5 * COLUMN_SPACING - BENCH_DRAW_LENGTH / 2, LAWRENCE_STAIR_X0 - 1.5 * COLUMN_SPACING + BENCH_DRAW_LENGTH / 2, BENCH_TOP_ALIGNED_Y, BENCH_DEPTH, "down"),   # between the 2 pairs left of the stair; same as the bench right of the stair (user)
    (BRIDGE_STAIR_X0 - 1.5 * COLUMN_SPACING - BENCH_DRAW_LENGTH / 2, BRIDGE_STAIR_X0 - 1.5 * COLUMN_SPACING + BENCH_DRAW_LENGTH / 2, BENCH_TOP_ALIGNED_Y, BENCH_DEPTH, "down"),   # user: pushed up, people face down
]

# Info boards (small hatched boxes in the sketch): (x_start, x_end, y_center, depth)
INFO_BOARDS = [(LEFT_BENCH_X1 - BENCH_LENGTH - 1.5 - 1.0, LEFT_BENCH_X1 - BENCH_LENGTH - 1.5, CENTER_Y, 0.25), (RUN_START - 2.5, RUN_START - 1.5, CENTER_Y, 0.25)]   # centered between the two pairs around it

# Vertical circulation: (kind, x_start, x_end, label, up_direction)
#   up_direction = "left" / "right" (which way you walk while going UP), or None
#   optional 6th value: "wide" (0.5 from each yellow strip) / "top" / "bottom" = sits in that half of the white area (default: centered between column rows)
# stairs are placed by their bottom (entrance) end; they go up toward the left, so x_start = x_end - STAIR_LENGTH
STAIRS = [
    ("stairs", LAWRENCE_STAIR_X0, LAWRENCE_STAIR_X0 + STAIR_LENGTH, "Stairs", "left"),
    ("stairs", BRIDGE_STAIR_X0, BRIDGE_STAIR_X0 + STAIR_LENGTH, "Stairs", "left"),     # confirmed by user: goes up toward the left
    ("stairs", RIGHT_STAIR_X0, RIGHT_STAIR_X0 + STAIR_LENGTH, "Stairs", "left"),   # confirmed by user; matches the "6" in the sketch
    ("stairs", WIDE_STAIR_A_X0 + 3 * WIDE_SPACING, WIDE_STAIR_A_X0 + 3 * WIDE_SPACING + STAIR_LENGTH, "Stairs", "right"),   # user 19:27 ET: goes UP toward the right   # user 19:24 ET: one slot left (2 pairs before the next stair); "아 아니다" read as undoing the arrow flip   # user 19:22 ET: stair starts at the pair just right of the split (4 gaps from WIDE_START); all pairs kept   # user 19:12 ET: another missing stair near here; placed in the first 6-wide gap (pin was ~2 left of it; direction assumed up-left)
    ("stairs", WIDE_STAIR_B_X0, WIDE_STAIR_B_X0 + STAIR_LENGTH, "Stairs", "left"),   # user 19:11 ET: a stair was missing here; fits exactly between two 6-spaced pairs (direction assumed up-left)
    ("escalator", ESC0_X0, ESC0_X1, "Escalator", "left", "wide"),   # user: escalator here (not columns), same size as ESC1, 3 to the center column; direction from the sketch arrow (unconfirmed)
    ("escalator", ESC1_X0, ESC1_X1, "Escalator", "right", "wide"),   # user: 0.5 from each yellow strip -> 2 wide;   # user: goes UP toward the right
    # lower band of sketch row 3 (now attached on the left, negative x):
    # user: at the left end, elevator on the Court St (top) side, escalator on the DeKalb (bottom) side
    ("elevator", PLATFORM_START, PLATFORM_START + 1.8, "Elevator", None, "top"),   # user 19:05 ET: moved to the very left end       # "Elev to Jay & Willoughby Sts"
    ("escalator", LEFT_ESC_X0, LEFT_ESC_X1, "Escalator", "left", "bottom"),   # user 19:05 ET: 12 long like the others but narrower (bottom half)   # goes UP toward the left; length assumed like the other escalator
    ("stairs", LEFT_STAIR_X0, LEFT_STAIR_X0 + STAIR_LENGTH, "Stairs", "left"),   # user confirmed: right in front of the elevator, goes UP toward the left
]
STAIR_DEPTH = COLUMN_GAP  # assumption: stairs fit in the gap between the two column rows

# Streets above the platform (sketch labels): (x, name)
STREETS = [(CONFIRMED_START + 0.4, "Lawrence St"), (CONFIRMED_START + 32.8, "Bridge St")]

# Open questions shown as numbered markers in the review version: (number, x, y)
QUESTIONS = [
    (2, WIDE_START + 1.5 * WIDE_SPACING, CENTER_Y),   # "down/up arrows + bar" in row 2 (stairs?)
    (3, (WIDE_STAIR_B_X0 + STAIR_LENGTH + CONFIRMED_START) / 2, CENTER_Y),   # "up arrow + bar, 1.5" in row 2 (stairs?)
    (4, -11.1 + LEFT_SHIFT, ROW_TOP_Y),   # "O" with "4" near the elevator in the lower band: trash bin?
    (5, -17.8 + LEFT_SHIFT, CENTER_Y),    # where does the platform actually end on the left?
]

# user 19:07 ET: the area in front of a stair entrance (its lower end) is a no-blocking zone for the robot -> red.
# user 19:30 ET: red zone goes on the TAIL end of the UP arrow (where people step on), for every stair and escalator. Length is an assumption.
KEEP_CLEAR_LENGTH = 2.0
KEEP_CLEAR_KINDS = ("stairs", "escalator", "elevator")   # user 19:07 ET: all stairs, escalators and the elevator
ELEVATOR_DOOR = "right"   # assumed: elevator door faces the platform (right side)

# user 19:17 ET: also make a two-image version split in half. Split in the empty stretch between the two middle
# pairs of the 4 six-spaced pairs (nothing is cut there).
SPLIT_X = WIDE_STAIR_A_X0 + 1.5 * WIDE_SPACING   # moved so the cut does not pass through a stair

# Per-item override of which end gets the red keep-clear zone: {x_start of the stair: "left" | "right"}
# user 19:27 ET: the up-right stair at WIDE_START+18 has its red zone on the RIGHT end
KEEP_CLEAR_SIDE_OVERRIDE = {}   # user 19:30 ET: global rule (tail end), no overrides

# Green "good place for the robot to step in / wait" zones: (x_start, x_end), drawn between the column rows.
# user 19:32 ET: from the pair right of the Lawrence-left bench to the Lawrence stair (bin sits inside it)
GOOD_ZONES = [   # user 19:33 ET: removed the small zone left of the Lawrence stair
              # user 19:32 ET: from the right end of the up-right stair to the next stair (3 gaps of 6)
              (WIDE_STAIR_A_X0 + 4 * WIDE_SPACING + COLUMN_SIZE / 2, WIDE_STAIR_B_X0 - COLUMN_SIZE / 2),
              # user 19:33 ET: from the pair right of the last bin to the right stair (4 gaps of 4)
              (RUN_START + COLUMN_SPACING + COLUMN_SIZE / 2, RIGHT_STAIR_X0 - COLUMN_SIZE / 2),
              # user 19:33 ET: from the 2nd pair right of the right stair to the right end
              (RIGHT_STAIR_X0 + STAIR_LENGTH + 2 * COLUMN_SPACING + COLUMN_SIZE / 2, PLATFORM_LENGTH),
              # user 19:34 ET: from pair NARROW_START to the pair at WIDE_START+6 (pin ended between it and the split)
              (NARROW_START + COLUMN_SIZE / 2, WIDE_START + WIDE_SPACING - COLUMN_SIZE / 2)]

# user 19:35 ET: screens on the tunnel wall, on the OUTER side of both tracks, here and there.
# Spacing/length are assumptions; anchored at the user's pin (~Bridge St).
SCREEN_LENGTH = 4
SCREEN_SPACING = 30
SCREEN_ANCHOR = BRIDGE_STAIR_X0 - 2.5
SCREENS = sorted({round(SCREEN_ANCHOR + k * SCREEN_SPACING, 3) for k in range(-10, 10)
                  if PLATFORM_START + 2 <= SCREEN_ANCHOR + k * SCREEN_SPACING <= PLATFORM_LENGTH - SCREEN_LENGTH - 2})

# Stars (markers): (x, y). user 20:19 ET: star at the pin (just right of pair NARROW_START+8, inside the green zone)
STARS = [(NARROW_START + 3 + NARROW_SPACING + 0.6, CENTER_Y)]
