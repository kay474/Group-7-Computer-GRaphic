
"""
Task 6: Data Plotting Program

"""

import csv
import os
from PIL import ImageDraw, ImageFont

from canvas import Canvas
from bresenham import draw_line
from line_clipping import cohen_sutherland, point_clip
from viewport import window_to_viewport


# ==================================================
# 1. CONFIGURATION
# ==================================================

CANVAS_WIDTH = 900
CANVAS_HEIGHT = 600

# Plot viewport (mathematical coordinates)
PLOT_LEFT = 100
PLOT_RIGHT = 820
PLOT_BOTTOM = 100
PLOT_TOP = 500

# Data window
WORLD_X_MIN = 0
WORLD_X_MAX = 12
WORLD_Y_MIN = 0
WORLD_Y_MAX = 350

MAX_RAINFALL = 350

# Colours
BLACK = (0, 0, 0)
BLUE = (40, 90, 170)
RED = (190, 55, 65)
GREY = (220, 220, 220)
WHITE = (255, 255, 255)
DARK_GREY = (80, 80, 80)

# Paths
CODE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(os.path.dirname(CODE_DIR))

DATA_FILE = os.path.join(
    PROJECT_DIR,
    "task6_plotter",
    "data",
    "bamenda_rainfall.csv"
)

OUTPUT_FILE = os.path.join(
    PROJECT_DIR,
    "task6_plotter",
    "outputs",
    "bamenda_rainfall_chart.png"
)


# ==================================================
# 2. FONT AND TEXT FUNCTIONS
# ==================================================

def get_font(size=12):
    """Load a readable font."""

    try:
        return ImageFont.truetype("DejaVuSans.ttf", size)
    except OSError:
        return ImageFont.load_default()


def draw_text(image_draw, x, y, message, size=12, colour=BLACK):
    """
    Draw text using mathematical coordinates.

    Canvas uses y-up coordinates, while Pillow text
    uses y-down coordinates. This function converts them.
    """

    font = get_font(size)

    text = str(message)
    bbox = image_draw.textbbox((0, 0), text, font=font)
    text_height = bbox[3] - bbox[1]

    image_y = CANVAS_HEIGHT - y - text_height

    image_draw.text(
        (x, image_y),
        text,
        fill=colour,
        font=font
    )


# ==================================================
# 3. BRESENHAM DRAWING HELPER
# ==================================================

def draw_chart_line(
    canvas,
    x1,
    y1,
    x2,
    y2,
    colour=BLACK,
    pattern="11111111",
    width=1
):
    """Draw a line using the group's Bresenham algorithm."""

    draw_line(
        canvas,
        int(round(x1)),
        int(round(y1)),
        int(round(x2)),
        int(round(y2)),
        colour=colour,
        pattern=pattern,
        width=width
    )


# ==================================================
# 4. READ RAINFALL DATA
# ==================================================

def read_rainfall_data(filename):
    """Read monthly rainfall data from a CSV file."""

    months = []
    rainfall = []

    if not os.path.exists(filename):
        raise FileNotFoundError(
            f"Rainfall data file not found: {filename}"
        )

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("The CSV file has no header.")

        required = {"Month", "Rainfall"}

        if not required.issubset(set(reader.fieldnames)):
            raise ValueError(
                "CSV must contain Month and Rainfall columns."
            )

        for row in reader:
            month = row["Month"].strip()

            try:
                value = float(row["Rainfall"])
            except (ValueError, TypeError):
                raise ValueError(
                    f"Invalid rainfall value for {month}."
                )

            if not month:
                raise ValueError("A month name is missing.")

            if not WORLD_Y_MIN <= value <= WORLD_Y_MAX:
                raise ValueError(
                    f"Rainfall for {month} must be between "
                    f"{WORLD_Y_MIN} and {WORLD_Y_MAX}."
                )

            months.append(month)
            rainfall.append(value)

    if len(months) != 12:
        raise ValueError(
            f"Expected 12 monthly records; found {len(months)}."
        )

    return months, rainfall


# ==================================================
# 5. WINDOW-TO-VIEWPORT TRANSFORMATION
# ==================================================

def map_to_viewport(x, y):
    """
    Convert a data coordinate into a viewport pixel coordinate.

    Uses the window_to_viewport function implemented in Task 5.
    """

    viewport_x, viewport_y = window_to_viewport(
        x,
        y,
        WORLD_X_MIN,
        WORLD_Y_MIN,
        WORLD_X_MAX,
        WORLD_Y_MAX,
        PLOT_LEFT,
        PLOT_BOTTOM,
        PLOT_RIGHT,
        PLOT_TOP
    )

    return round(viewport_x), round(viewport_y)


# ==================================================
# 6. DRAWING AXES AND GRID
# ==================================================

def draw_axes(canvas):
    """Draw the horizontal and vertical axes."""

    draw_chart_line(
        canvas,
        PLOT_LEFT, PLOT_BOTTOM,
        PLOT_RIGHT, PLOT_BOTTOM,
        BLACK, width=2
    )

    draw_chart_line(
        canvas,
        PLOT_LEFT, PLOT_BOTTOM,
        PLOT_LEFT, PLOT_TOP,
        BLACK, width=2
    )


def draw_ticks(canvas, image_draw):
    """Draw rainfall grid lines and axis tick labels."""

    for value in range(0, MAX_RAINFALL + 1, 50):

        _, y = map_to_viewport(0, value)

        # Horizontal grid line
        draw_chart_line(
            canvas,
            PLOT_LEFT, y,
            PLOT_RIGHT, y,
            GREY
        )

        # Y-axis tick
        draw_chart_line(
            canvas,
            PLOT_LEFT - 6, y,
            PLOT_LEFT, y,
            BLACK
        )

        draw_text(
            image_draw,
            PLOT_LEFT - 42,
            y - 5,
            value,
            12
        )

    # X-axis ticks at monthly positions
    for index in range(12):

        x, _ = map_to_viewport(index + 0.5, 0)

        draw_chart_line(
            canvas,
            x, PLOT_BOTTOM,
            x, PLOT_BOTTOM - 6,
            BLACK
        )


# ==================================================
# 7. DRAW PATTERN-FILLED BARS
# ==================================================

def draw_pattern_bar(canvas, left, right, bottom, top):
    """
    Draw a rectangular bar with diagonal hatch lines.

    Every hatch line is kept inside the bar boundaries.
    """

    if top <= bottom:
        return

    # Bar outline
    draw_chart_line(canvas, left, bottom, left, top, BLUE, width=2)
    draw_chart_line(canvas, right, bottom, right, top, BLUE, width=2)
    draw_chart_line(canvas, left, top, right, top, BLUE, width=2)
    draw_chart_line(canvas, left, bottom, right, bottom, BLUE, width=2)

    height = top - bottom
    spacing = 9

    # Diagonal hatch lines
    for start_x in range(left - height, right + 1, spacing):

        x1 = max(left, start_x)
        x2 = min(right, start_x + height)

        if x1 > x2:
            continue

        y1 = bottom + (x1 - start_x)
        y2 = bottom + (x2 - start_x)

        draw_chart_line(
            canvas,
            x1, y1,
            x2, y2,
            BLUE
        )


def draw_bars(canvas, rainfall):
    """Draw a pattern-filled bar for every month."""

    bar_width = 30

    for index, value in enumerate(rainfall):

        # Place each bar at the centre of its month interval
        data_x = index + 0.5

        centre_x, top_y = map_to_viewport(data_x, value)

        left = centre_x - bar_width // 2
        right = centre_x + bar_width // 2

        # Constrain bar coordinates to the plot viewport
        left = max(PLOT_LEFT, left)
        right = min(PLOT_RIGHT, right)
        top_y = max(PLOT_BOTTOM, min(PLOT_TOP, top_y))

        draw_pattern_bar(
            canvas,
            left,
            right,
            PLOT_BOTTOM,
            top_y
        )


# ==================================================
# 8. COHEN-SUTHERLAND LINE CLIPPING
# ==================================================

def clip_line(x1, y1, x2, y2):
    """
    Clip a line segment against the data window.

    Uses the Cohen-Sutherland implementation from Task 5.
    """

    return cohen_sutherland(
        x1, y1, x2, y2,
        WORLD_X_MIN,
        WORLD_Y_MIN,
        WORLD_X_MAX,
        WORLD_Y_MAX
    )


# ==================================================
# 9. DRAW DASHED LINE GRAPH
# ==================================================

def draw_line_graph(canvas, rainfall):
    """
    Draw a dashed line connecting monthly rainfall values.

    The line is clipped before its endpoints are mapped
    into viewport coordinates.
    """

    for index in range(len(rainfall) - 1):

        x1 = index + 0.5
        y1 = rainfall[index]

        x2 = index + 1.5
        y2 = rainfall[index + 1]

        clipped = clip_line(x1, y1, x2, y2)

        if clipped is None:
            continue

        cx1, cy1, cx2, cy2 = clipped

        vx1, vy1 = map_to_viewport(cx1, cy1)
        vx2, vy2 = map_to_viewport(cx2, cy2)

        # 4 drawn pixels followed by 4 blank pixels
        draw_chart_line(
            canvas,
            vx1, vy1,
            vx2, vy2,
            RED,
            pattern="11110000",
            width=2
        )


# ==================================================
# 10. DRAW POINT MARKERS
# ==================================================

def draw_markers(canvas, rainfall):
    """Draw square markers at each monthly data point."""

    marker_size = 5

    for index, value in enumerate(rainfall):

        data_x = index + 0.5

        # Check whether the data point is inside the window
        if point_clip(
            data_x,
            value,
            WORLD_X_MIN,
            WORLD_Y_MIN,
            WORLD_X_MAX,
            WORLD_Y_MAX
        ) is None:
            continue

        x, y = map_to_viewport(data_x, value)

        # Draw a small square marker
        for dx in range(-marker_size, marker_size + 1):
            for dy in range(-marker_size, marker_size + 1):

                px = x + dx
                py = y + dy

                if (
                    PLOT_LEFT <= px <= PLOT_RIGHT
                    and PLOT_BOTTOM <= py <= PLOT_TOP
                ):
                    canvas.set_pixel(px, py, RED)


# ==================================================
# 11. DRAW LEGEND
# ==================================================

def draw_legend(canvas, image_draw):
    """Draw a legend explaining the bar and line symbols."""

    left = 590
    right = 815
    bottom = 515
    top = 580

    # Legend box
    draw_chart_line(canvas, left, bottom, right, bottom, BLACK)
    draw_chart_line(canvas, left, top, right, top, BLACK)
    draw_chart_line(canvas, left, bottom, left, top, BLACK)
    draw_chart_line(canvas, right, bottom, right, top, BLACK)

    # Bar symbol
    draw_chart_line(
        canvas, 605, 560, 625, 560,
        BLUE, pattern="11110000", width=3
    )

    draw_text(
        image_draw, 635, 555,
        "Monthly rainfall (bar)", 12
    )

    # Dashed line symbol
    draw_chart_line(
        canvas, 605, 535, 625, 535,
        RED, pattern="11110000", width=2
    )

    draw_text(
        image_draw, 635, 530,
        "Rainfall trend (line)", 12
    )


# ==================================================
# 12. CHART TITLE AND LABELS
# ==================================================

def draw_chart_labels(image_draw, months):
    """Draw the chart title, axis labels and month names."""

    draw_text(
        image_draw,
        300, 555,
        "MONTHLY RAINFALL IN BAMENDA",
        20
    )

    draw_text(
        image_draw,
        400, 25,
        "Months of the year",
        14
    )

    draw_text(
        image_draw,
        12, 520,
        "Rainfall (mm)",
        13
    )

    # Month names below the horizontal axis
    for index, month in enumerate(months):

        x, _ = map_to_viewport(index + 0.5, 0)

        draw_text(
            image_draw,
            x - 12,
            72,
            month[:3],
            11,
            DARK_GREY
        )


# ==================================================
# 13. MAIN PROGRAM
# ==================================================

def main():
    """Execute the complete rainfall plotting program."""

    # Read data
    months, rainfall = read_rainfall_data(DATA_FILE)

    # Create output directory
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    # Create canvas and Pillow text drawing object
    canvas = Canvas(
        CANVAS_WIDTH,
        CANVAS_HEIGHT,
        WHITE
    )

    image_draw = ImageDraw.Draw(canvas.image)

    # Draw chart components
    draw_ticks(canvas, image_draw)
    draw_bars(canvas, rainfall)
    draw_line_graph(canvas, rainfall)
    draw_markers(canvas, rainfall)
    draw_axes(canvas)

    # Draw labels and legend
    draw_chart_labels(image_draw, months)
    draw_legend(canvas, image_draw)

    # Save chart
    canvas.save(OUTPUT_FILE)

    print("\n====================================")
    print("RAINFALL CHART GENERATED SUCCESSFULLY")
    print("====================================")
    print(f"Months plotted: {len(months)}")
    print(f"Highest rainfall: {max(rainfall)} mm")
    print(f"Lowest rainfall: {min(rainfall)} mm")
    print(f"Output file: {OUTPUT_FILE}")
    print("====================================\n")


if __name__ == "__main__":
    main()
