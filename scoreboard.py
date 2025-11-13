from rgbmatrix import RGBMatrix, RGBMatrixOptions
from PIL import Image, ImageDraw, ImageFont
import time

# === MATRIX CONFIG ===
options = RGBMatrixOptions()
options.rows = 32
options.cols = 64
options.chain_length = 1
options.parallel = 1
options.hardware_mapping = "adafruit-hat"  # important for your bonnet

matrix = RGBMatrix(options=options)


def main():
    width = matrix.width
    height = matrix.height

    # Off-screen image we draw onto
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)

    # Fonts: one for team/score, one for status
    try:
        font_team = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 9
        )
        font_score = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14
        )
        font_status = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 7
        )
    except IOError:
        font_team = font_score = font_status = ImageFont.load_default()

    # Fake game data for now
    home_abbr = "WSH"
    away_abbr = "NYR"
    home_score = 3
    away_score = 2
    game_status = "2nd 12:34"  # could be "FINAL", "1st 03:21", etc.

    while True:
        # Clear background to black
        draw.rectangle((0, 0, width, height), fill=(0, 0, 0))

        # --- Top bar: team blocks ---
        # Left team block (home)
        draw.rectangle((0, 0, 31, 9), fill=(170, 0, 0))  # Caps red-ish
        # Right team block (away)
        draw.rectangle((32, 0, 63, 9), fill=(0, 0, 160))  # Rangers blue-ish

        # Team abbreviations (white text)
        draw.text((2, 0), home_abbr, fill=(255, 255, 255), font=font_team)
        draw.text((34, 0), away_abbr, fill=(255, 255, 255), font=font_team)

        # --- Middle: scores big ---
        score_text = f"{home_score}-{away_score}"
        # Rough centering of the score text
        # Measure text using textbbox (modern Pillow)
        bbox = draw.textbbox((0, 0), score_text, font=font_score)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]       

        score_x = (width - w) // 2
        score_y = (height - h) // 2 - 2     

        draw.text((score_x, score_y), score_text, fill=(255, 255, 0), font=font_score)

        # --- Bottom: status line ---
        # Example: "2nd 12:34" or "FINAL"
        status_y = height - 8  # near bottom
        draw.text((2, status_y), game_status, fill=(200, 200, 200), font=font_status)

        # Push to matrix
        matrix.SetImage(image)

        time.sleep(0.1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        matrix.Clear()
