import os
from PIL import Image, ImageDraw, ImageFont

def create_newspaper():
    width, height = 1024, 1024
    image = Image.new("RGB", (width, height), color="#F7F4EE") # Warm off-white paper background
    draw = ImageDraw.Draw(image)

    # Fonts
    serif_black = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
    serif_bold = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
    serif_reg = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
    sans_bold = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
    sans_reg = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

    font_masthead = ImageFont.truetype(serif_black, 58)
    font_date = ImageFont.truetype(sans_bold, 15)
    font_lead_kicker = ImageFont.truetype(sans_bold, 12)
    font_lead_head = ImageFont.truetype(serif_bold, 32)
    font_lead_body = ImageFont.truetype(serif_reg, 18)
    
    font_grid_kicker = ImageFont.truetype(sans_bold, 11)
    font_grid_head = ImageFont.truetype(serif_bold, 20)
    font_grid_body = ImageFont.truetype(serif_reg, 14)
    
    font_footer = ImageFont.truetype(sans_reg, 12)

    margin = 40
    usable_width = width - (2 * margin)

    # Helper for text wrapping
    def wrap_text(text, font, max_w):
        words = text.split()
        lines = []
        current = []
        for word in words:
            test_line = " ".join(current + [word])
            bbox = font.getbbox(test_line)
            if (bbox[2] - bbox[0]) <= max_w:
                current.append(word)
            else:
                if current:
                    lines.append(" ".join(current))
                    current = [word]
                else:
                    lines.append(word)
                    current = []
        if current:
            lines.append(" ".join(current))
        return lines

    # --- 1. MASTHEAD ---
    y = 30
    draw.line([(margin, y), (width - margin, y)], fill="#111111", width=3)
    y += 10 # More air above text
    
    masthead_text = "THE WORLD TODAY"
    bbox = font_masthead.getbbox(masthead_text)
    mw = bbox[2] - bbox[0]
    mh = bbox[3] - bbox[1]
    mx = (width - mw) / 2
    draw.text((mx, y), masthead_text, font=font_masthead, fill="#111111")
    y += mh + 12 # More air below text before rules

    draw.line([(margin, y), (width - margin, y)], fill="#111111", width=1)
    y += 4
    draw.line([(margin, y), (width - margin, y)], fill="#111111", width=1)
    y += 8

    # --- 2. DATE BAR ---
    date_height = 28
    draw.rectangle([margin, y, width - margin, y + date_height], fill="#111111")
    date_text = "WEDNESDAY, 25 NOVEMBER 2026"
    bbox = font_date.getbbox(date_text)
    dw = bbox[2] - bbox[0]
    dh = bbox[3] - bbox[1]
    dx = (width - dw) / 2
    dy = y + (date_height - dh) / 2 - 2
    draw.text((dx, dy), date_text, font=font_date, fill="#FFFFFF")
    y += date_height + 24

    # --- 3. LEAD STORY ---
    draw.text((margin, y), "LEAD STORY · GLOBAL ECONOMY", font=font_lead_kicker, fill="#555555")
    y += 18

    lead_head_text = "US PROPOSES NEW TARIFFS ON 14 TRADING PARTNERS"
    for line in wrap_text(lead_head_text, font_lead_head, usable_width):
        draw.text((margin, y), line, font=font_lead_head, fill="#111111")
        y += 38
    
    y += 8
    lead_body_text = "Washington targets excess industrial capacity, with the highest rates aimed at China."
    for line in wrap_text(lead_body_text, font_lead_body, usable_width):
        draw.text((margin, y), line, font=font_lead_body, fill="#333333")
        y += 26

    y += 20
    draw.line([(margin, y), (width - margin, y)], fill="#111111", width=2)
    y += 24

    # --- 4. GRID OF 5 STORIES (spread to fill lower page) ---
    col_width = (usable_width - 40) / 2
    col1_x = margin
    col2_x = margin + col_width + 40

    stories = [
        ("MIDDLE EAST", "Houthi Strike Hits Riyadh Tower, 11 Injured", "Second such attack within a week."),
        ("TECHNOLOGY", "Huawei Convicted in US Criminal Trial", "Guilty on 10 of 12 counts in federal court."),
        ("SPACE", "Shenzhou-24 Docks at Tiangong", "Pakistan's first astronaut, Muhammad Zeeshan Ali, aboard."),
        ("EGYPT", "Tanker Blast on Cairo Ring Road Kills 31", "21 injured and 27 vehicles burned in the fire."),
        ("MARKETS", "Asian Stocks Fall as AI Shares Slide", "Tokyo, Seoul and Taipei all close lower.")
    ]

    left_stories = stories[:3]
    right_stories = stories[3:]

    def draw_story_block(x, start_y, kicker, head, body, max_w):
        cy = start_y
        draw.text((x, cy), kicker, font=font_grid_kicker, fill="#666666")
        cy += 16
        head_lines = wrap_text(head, font_grid_head, max_w)
        for line in head_lines:
            draw.text((x, cy), line, font=font_grid_head, fill="#111111")
            cy += 26
        cy += 4
        body_lines = wrap_text(body, font_grid_body, max_w)
        for line in body_lines:
            draw.text((x, cy), line, font=font_grid_body, fill="#444444")
            cy += 20
        return cy

    # Draw Left Column (3 stories with generous spacing to reach down)
    ly = y
    for i, (kicker, head, body) in enumerate(left_stories):
        ly = draw_story_block(col1_x, ly, kicker, head, body, col_width)
        if i < len(left_stories) - 1:
            ly += 22
            draw.line([(col1_x, ly), (col1_x + col_width, ly)], fill="#DDDDDD", width=1)
            ly += 22

    # Draw Right Column (2 stories distributed with generous spacing to match height)
    ry = y
    for i, (kicker, head, body) in enumerate(right_stories):
        ry = draw_story_block(col2_x, ry, kicker, head, body, col_width)
        if i < len(right_stories) - 1:
            ry += 55
            draw.line([(col2_x, ry), (col2_x + col_width, ry)], fill="#DDDDDD", width=1)
            ry += 55

    # Vertical divider between columns
    grid_bottom = max(ly, ry) + 20
    draw.line([(col1_x + col_width + 20, y - 5), (col1_x + col_width + 20, grid_bottom)], fill="#CCCCCC", width=1)

    # --- 5. FOOTER ---
    footer_y = 975
    draw.line([(margin, footer_y - 12), (width - margin, footer_y - 12)], fill="#111111", width=1)
    
    footer_text = "Sources: Reuters · CNN · AP · The Times · Standard Topic · The Russell Record · BusinessWorld"
    bbox = font_footer.getbbox(footer_text)
    fw = bbox[2] - bbox[0]
    fx = (width - fw) / 2
    draw.text((fx, footer_y), footer_text, font=font_footer, fill="#444444")

    # Save
    output_path = "/home/hatch/workspace/makefun/entries/news-image/entry.png"
    image.save(output_path, "PNG")
    print(f"Saved {output_path}")

if __name__ == "__main__":
    create_newspaper()
