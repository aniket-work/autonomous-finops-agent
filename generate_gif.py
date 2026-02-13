import os
import random
import time
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import matplotlib.pyplot as plt
import io

# Configuration
WIDTH, HEIGHT = 800, 600
BG_COLOR = (30, 30, 30)
TERM_BG = (40, 44, 52)
TEXT_COLOR = (171, 178, 191)
ACCENT_COLOR = (97, 175, 239)
FONT_SIZE = 16
FONT_PATH = "/System/Library/Fonts/Monaco.ttf"  # Mac default

def create_base_frame():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)
    
    # Terminal Window with Shadow
    margin = 50
    term_rect = [margin, margin, WIDTH-margin, HEIGHT-margin]
    
    # Shadow
    shadow_offset = 15
    draw.rectangle(
        [term_rect[0]+shadow_offset, term_rect[1]+shadow_offset,
         term_rect[2]+shadow_offset, term_rect[3]+shadow_offset],
        fill=(15, 15, 15)
    )
    
    # Window Body
    draw.rectangle(term_rect, fill=TERM_BG)
    
    # Title Bar
    title_bar_height = 30
    draw.rectangle(
        [term_rect[0], term_rect[1], term_rect[2], term_rect[1]+title_bar_height],
        fill=(33, 37, 43)
    )
    
    # Window Buttons
    btn_y = term_rect[1] + 10
    draw.ellipse([term_rect[0]+15, btn_y, term_rect[0]+25, btn_y+10], fill=(255, 95, 86)) # Red
    draw.ellipse([term_rect[0]+35, btn_y, term_rect[0]+45, btn_y+10], fill=(255, 189, 46)) # Yellow
    draw.ellipse([term_rect[0]+55, btn_y, term_rect[0]+65, btn_y+10], fill=(39, 201, 63)) # Green
    
    # Title Text
    try:
        font = ImageFont.truetype(FONT_PATH, 14)
        draw.text((term_rect[0] + (WIDTH-2*margin)//2 - 60, term_rect[1]+7), "finops_agent -- zsh", font=font, fill=(150, 150, 150))
    except:
        pass

    return img, (term_rect[0]+20, term_rect[1]+45)

def get_font(size=FONT_SIZE):
    try:
        return ImageFont.truetype(FONT_PATH, size)
    except:
        return ImageFont.load_default()

def generate_terminal_frames():
    frames = []
    base, start_pos = create_base_frame()
    font = get_font()
    
    lines = []
    current_line = ""
    cursor_visible = True
    
    commands = [
        ("user@devops:~$ python main.py", 0.05),
    ]
    
    logs = [
        "🚀 Initializing Autonomous FinOps Agent...",
        "🔍 Scanning Cloud Environment (Mock AWS)...",
        "   Creating mock EC2 instances...",
        "   Generating EBS volumes...",
        "   Retrieving RDS snapshots...",
        "✅ Discovered 30 Instances, 25 Volumes, 20 Snapshots.",
        "🧠 Analyzing for Cost Inefficiencies...",
        "   ➤ Detected 8 idle EC2 instances.",
        "   ➤ Detected 5 unattached EBS volumes.",
        "   ➤ Detected 12 aged snapshots.",
        "🤖 Autonomous Actions:",
        "   Applying remediation: Stopping i-0ab3...",
        "   Applying remediation: Deleting vol-0f8a...",
        "✅ All actions executed successfully.",
        "",
        "+-----------------------------------------------+",
        "|           FINOPS SAVINGS REPORT               |",
        "+-------------------+--------------+------------+",
        "| Resource Type     | Issues Found | Est. Save  |",
        "+-------------------+--------------+------------+",
        "| EC2 Instances     | 8            | $340.00    |",
        "| EBS Volumes       | 5            | $120.00    |",
        "| RDS Snapshots     | 12           | $95.00     |",
        "+-------------------+--------------+------------+",
        "| TOTAL SAVINGS     |              | $555.00    |",
        "+-------------------+--------------+------------+"
    ]

    # function to draw text matches print
    def draw_term(text_lines, curr_line, cursor):
        frame = base.copy()
        draw = ImageDraw.Draw(frame)
        y = start_pos[1]
        
        # Draw history
        for line in text_lines[-18:]: # Show last 18 lines
            draw.text((start_pos[0], y), line, font=font, fill=TEXT_COLOR)
            y += FONT_SIZE + 4
            
        # Draw current line
        draw.text((start_pos[0], y), curr_line, font=font, fill=TEXT_COLOR)
        
        if cursor:
             w = draw.textlength(curr_line, font=font)
             draw.rectangle([start_pos[0]+w, y+2, start_pos[0]+w+8, y+FONT_SIZE], fill=ACCENT_COLOR)
        
        return frame

    # 1. Typing Logic
    for cmd, speed in commands:
        for char in cmd:
            current_line += char
            frames.append(draw_term(lines, current_line, True))
            if random.random() < 0.2: frames.append(draw_term(lines, current_line, False)) # Flicker
        
        lines.append(current_line)
        current_line = ""
        frames.append(draw_term(lines, "", True))
        
    # 2. Log Scrolling Logic
    for log in logs:
        lines.append(log)
        frames.append(draw_term(lines, "", False))
        if "Checking" in log or "Applying" in log:
            time.sleep(0.0) # No actual sleep, just logic placeholder
            # Add some duplicate frames to simulate processing time
            for _ in range(3): frames.append(draw_term(lines, "", True))
    
    # Hold final terminal state
    last_frame = frames[-1]
    for _ in range(20): frames.append(last_frame)
    
    return frames

def create_ui_dashboard():
    # Create matplotlib figures
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5), dpi=100)
    fig.patch.set_facecolor('#282c34')
    
    # Pie Chart
    sizes = [340, 120, 95]
    labels = ['EC2', 'EBS', 'Snapshots']
    colors = ['#61afef', '#e06c75', '#98c379']
    
    wedges, texts, autotexts = ax1.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
    ax1.set_title("Projected Savings by Resource", color='white')
    
    for text in texts + autotexts:
        text.set_color('white')
        
    # Bar Chart
    categories = ['Before', 'After']
    values = [2400, 1845]
    ax2.bar(categories, values, color=['#e06c75', '#98c379'])
    ax2.set_title("Monthly Cloud Spend ($)", color='white')
    ax2.tick_params(colors='white')
    ax2.spines['bottom'].set_color('white')
    ax2.spines['left'].set_color('white')
    
    # Save to buffer
    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format='png', facecolor='#282c34')
    buf.seek(0)
    
    ui_img = Image.open(buf)
    
    # Composite onto base
    base = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    # Center the UI image
    ui_w, ui_h = ui_img.size
    # Resize if too big
    if ui_w > WIDTH - 40:
        ratio = (WIDTH - 40) / ui_w
        ui_img = ui_img.resize((int(ui_w*ratio), int(ui_h*ratio)))
    
    offset_x = (WIDTH - ui_img.width) // 2
    offset_y = (HEIGHT - ui_img.height) // 2
    base.paste(ui_img, (offset_x, offset_y))
    
    # Add Title
    draw = ImageDraw.Draw(base)
    font = get_font(24)
    draw.text((WIDTH//2 - 100, 50), "FinOps Dashboard", font=font, fill='white')
    
    return base

def generate_gif():
    print("Generating Terminal Frames...")
    term_frames = generate_terminal_frames()
    
    print("Generating UI Frame...")
    ui_frame = create_ui_dashboard()
    
    # Create transition frames (Crossfade)
    transition_frames = []
    last_term = term_frames[-1]
    steps = 15
    for i in range(steps):
        alpha = i / steps
        blended = Image.blend(last_term, ui_frame, alpha)
        transition_frames.append(blended)
        
    # Hold UI
    ui_hold = [ui_frame] * 30
    
    all_frames = term_frames + transition_frames + ui_hold
    
    # Global Palette Optimization (P-Mode)
    print("Optimizing Palette for LinkedIn...")
    sample = Image.new("RGB", (WIDTH, HEIGHT * 3))
    sample.paste(all_frames[0], (0,0))
    sample.paste(all_frames[len(all_frames)//2], (0,HEIGHT))
    sample.paste(all_frames[-1], (0,HEIGHT*2))
    palette = sample.quantize(colors=256, method=2)
    
    final_frames = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in all_frames]
    
    output_path = "images/title-animation.gif"
    final_frames[0].save(output_path, save_all=True, append_images=final_frames[1:], optimize=True, duration=100, loop=0)
    print(f"✅ Generated {output_path}")

if __name__ == "__main__":
    generate_gif()
