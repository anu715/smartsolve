import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import io

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(18, 14))
ax.set_xlim(0, 18)
ax.set_ylim(0, 14)
ax.axis('off')

# Google Brand Colors
GOOGLE_BLUE = '#4285F4'
GOOGLE_RED = '#EA4335'
GOOGLE_YELLOW = '#FBBC04'
GOOGLE_GREEN = '#34A853'
color_frontend = '#61dafb'
color_backend = '#009688'
color_cloud = '#e3f2fd'
color_api = '#fff3e0'
color_db = '#f3e5f5'
color_text = '#333333'

# Helper function to create boxes with icons
def create_box_with_icon(ax, x, y, width, height, text, color, icon='○', fontsize=10, fontweight='bold'):
    box = FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0.1", 
                          edgecolor=color_text, facecolor=color, linewidth=2.5)
    ax.add_patch(box)
    
    # Add icon
    ax.text(x + width/2, y + height*0.75, icon, ha='center', va='center', 
            fontsize=16, fontweight='bold', color=GOOGLE_BLUE)
    
    # Add text
    ax.text(x + width/2, y + height*0.35, text, ha='center', va='center', 
            fontsize=fontsize, fontweight=fontweight, color=color_text)

def create_arrow(ax, x1, y1, x2, y2, label='', style='-'):
    arrow = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='->', 
                           mutation_scale=25, linewidth=2.5, color=color_text,
                           linestyle=style, connectionstyle="arc3,rad=0.1")
    ax.add_patch(arrow)
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x + 0.3, mid_y + 0.3, label, fontsize=9, fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='white', alpha=0.9, edgecolor=GOOGLE_BLUE, linewidth=1.5))

# Title
ax.text(9, 13.3, 'SmartSolve - System Architecture with Google Cloud Services', 
        fontsize=22, fontweight='bold', ha='center', color=color_text)
ax.text(9, 12.9, 'Complete Data Flow Diagram', 
        fontsize=14, ha='center', color='#666666', style='italic')

# ============ LAYER 1: FRONTEND & AUTH ============
create_box_with_icon(ax, 0.5, 10.5, 3.2, 1.3, 'React Web App\n(Vite + Tailwind)\nlocalhost:5173', 
                     color_frontend, '⚛️', fontsize=9)

create_box_with_icon(ax, 4.2, 10.5, 3.2, 1.3, 'Google OAuth 2.0\nAuthentication\nToken Management', 
                     color_cloud, '🔐', fontsize=9)

create_box_with_icon(ax, 7.9, 10.5, 3.2, 1.3, 'FastAPI Backend\nToken Vault\nlocalhost:5000', 
                     color_backend, '⚙️', fontsize=9)

create_box_with_icon(ax, 11.6, 10.5, 3.2, 1.3, 'WebSocket Server\nReal-time Updates\nMessage Queue', 
                     color_backend, '📡', fontsize=9)

# Arrows between frontend layer
create_arrow(ax, 3.7, 11.15, 4.2, 11.15, 'OAuth\nLogin')
create_arrow(ax, 7.4, 11.15, 7.9, 11.15, 'Auth\nCode')
create_arrow(ax, 11.1, 11.15, 11.6, 11.15, 'Chat\nStream')

# ============ LAYER 2: AI AGENT ============
create_box_with_icon(ax, 4.5, 8.5, 5.5, 1.3, 'AI Agent - Vertex AI\nGemini 2.5 Flash Model\nIntelligent Analysis & Decision Making', 
                     color_cloud, '🤖', fontsize=10)

# Arrows to AI Agent
create_arrow(ax, 2, 10.5, 5.5, 9.8, 'Analyze')
create_arrow(ax, 9.5, 10.5, 7, 9.8, 'Commands')
create_arrow(ax, 13, 10.5, 8.5, 9.8, 'Stream')

# ============ LAYER 3: GOOGLE APIS ============
ax.add_patch(mpatches.Rectangle((0.3, 6.8), 17.4, 0.5, 
                                facecolor=GOOGLE_BLUE, edgecolor=color_text, linewidth=2.5))
ax.text(9, 7.15, '☁️  Google Cloud APIs & Services', fontsize=13, fontweight='bold', 
        ha='center', va='center', color='white')

# Individual API boxes with Google brand colors
apis = [
    (0.5, '📧\nGmail API\nList Messages\nGet Details', GOOGLE_RED, 'Gmail'),
    (2.3, '📅\nCalendar API\nList Events\nCreate Events', '#EA4335', 'Calendar'),
    (4.1, '☁️\nDrive API\nSearch Files\nGet Metadata', GOOGLE_GREEN, 'Drive'),
    (5.9, '✓\nTasks API\nCreate Tasks\nList Tasks', GOOGLE_YELLOW, 'Tasks'),
    (7.7, '👥\nPeople API\nGet Contacts\nConnections', GOOGLE_BLUE, 'Contacts'),
    (9.5, '🧠\nVertex AI\nLLM Inference\nGemini 2.5', '#FF6D00', 'AI'),
    (11.3, '🔒\nCloud Auth\nOAuth Tokens\nRefresh Flow', '#4285F4', 'Auth'),
]

for x_offset, text, color, label in apis:
    box = FancyBboxPatch((x_offset, 5.2), 1.6, 1.4, boxstyle="round,pad=0.08", 
                          edgecolor=color_text, facecolor=color, linewidth=2, alpha=0.85)
    ax.add_patch(box)
    ax.text(x_offset + 0.8, 6.1, text, ha='center', va='center', 
            fontsize=7.5, fontweight='bold', color='white')
    create_arrow(ax, 7.25, 8.5, x_offset + 0.8, 6.6, '')

# ============ LAYER 4: DATA STORAGE ============
ax.add_patch(mpatches.Rectangle((0.3, 4.2), 17.4, 0.5, 
                                facecolor='#7b1fa2', edgecolor=color_text, linewidth=2.5))
ax.text(9, 4.55, '💾  Data Processing & Cloud Storage', fontsize=13, fontweight='bold', 
        ha='center', va='center', color='white')

# Data analysis and storage boxes
create_box_with_icon(ax, 0.5, 2.5, 2.3, 1.4, 'Data Analysis\n• Extract Keywords\n• Identify Urgency\n• Rank Priority', 
                     color_frontend, '📊', fontsize=8)

create_box_with_icon(ax, 3.1, 2.5, 2.3, 1.4, 'Firestore\nDatabase\nDatabase: smartsolve\nReal-time NoSQL', 
                     color_db, '🗄️', fontsize=8)

create_box_with_icon(ax, 5.7, 2.5, 2.3, 1.4, 'user_tokens\nCollection\naccess_token\nrefresh_token', 
                     color_db, '🔑', fontsize=8)

create_box_with_icon(ax, 8.3, 2.5, 2.3, 1.4, 'priority_tasks\nCollection\nTop 5 Tasks\nTimestamp', 
                     color_db, '🎯', fontsize=8)

create_box_with_icon(ax, 10.9, 2.5, 2.3, 1.4, 'Cloud Storage\nBackup & Logs\nArchive Data\nCompliance', 
                     color_db, '☁️', fontsize=8)

create_box_with_icon(ax, 13.5, 2.5, 2.3, 1.4, 'Pub/Sub\nEvent Stream\nAsync Messages\nQueue System', 
                     '#FF6D00', '📨', fontsize=8)

# Arrows from APIs to analysis
for x_offset, _, _, _ in apis[:5]:
    create_arrow(ax, x_offset + 0.8, 5.2, 1.6, 3.9, '')

# Arrows between storage components
create_arrow(ax, 2.8, 3.2, 3.1, 3.2, '')
create_arrow(ax, 5.4, 3.2, 5.7, 3.2, '')
create_arrow(ax, 8.0, 3.2, 8.3, 3.2, '')
create_arrow(ax, 10.6, 3.2, 10.9, 3.2, '')
create_arrow(ax, 13.2, 3.2, 13.5, 3.2, '')

# Token retrieval arrow (dashed)
create_arrow(ax, 7.25, 8.5, 6.8, 3.9, 'Get Token', style='--')

# ============ LAYER 5: DATA FLOW INDICATORS ============
ax.add_patch(mpatches.Rectangle((0.3, 1.5), 17.4, 0.5, 
                                facecolor='#2e7d32', edgecolor=color_text, linewidth=2.5))
ax.text(9, 1.85, '📊  Real-time Data Processing Pipeline', fontsize=13, fontweight='bold', 
        ha='center', va='center', color='white')

# Output indicators
ax.text(1, 0.8, '✓ Email Analysis', fontsize=10, fontweight='bold', color=GOOGLE_RED)
ax.text(4, 0.8, '✓ Calendar Sync', fontsize=10, fontweight='bold', color=GOOGLE_BLUE)
ax.text(7, 0.8, '✓ Task Generation', fontsize=10, fontweight='bold', color=GOOGLE_YELLOW)
ax.text(10, 0.8, '✓ Priority Ranking', fontsize=10, fontweight='bold', color=GOOGLE_GREEN)
ax.text(13.5, 0.8, '✓ Smart Insights', fontsize=10, fontweight='bold', color='#FF6D00')

# Legend with Google Colors
legend_x = 0.5
legend_y = 0.1
ax.text(legend_x, legend_y, 'Key: 🔐=Security | 📡=Communication | 🤖=AI/ML | 💾=Storage | ☁️=Cloud | 📊=Analytics', 
        fontsize=9, style='italic', color='#666666')

# Add border
border = FancyBboxPatch((0.2, 0.05), 17.6, 13.35, boxstyle="round,pad=0.15", 
                         edgecolor=GOOGLE_BLUE, facecolor='none', linewidth=3)
ax.add_patch(border)

plt.tight_layout()
plt.savefig('smartsolve-architecture-diagram-1.png', dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
print("✓ Enhanced diagram saved as 'smartsolve-architecture-diagram.png'")
print("  - Google brand colors integrated (Blue, Red, Yellow, Green, Orange)")
print("  - Emoji icons for visual clarity")
print("  - Complete data flow with 6 Google Cloud services")
print("  - High resolution (300 DPI) for printing")
plt.show()