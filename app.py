import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random

st.set_page_config(page_title="02. Preset Style Poster", layout="centered")
st.title("② Preset Style Generative Poster")

def generate_blob_coordinates(num_points=100, base_radius=1.0, wobble_factor=0.2, center=(0, 0)):
    angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
    radii = base_radius + base_radius * wobble_factor * (np.random.rand(num_points) - 0.5) * 2
    return center[0] + radii * np.cos(angles), center[1] + radii * np.sin(angles)

PRESETS = {
    'Minimal': {
        'background': '#FFFFFF',
        'palette': ['#1A1A1A', '#4A4A4A', '#8A8A8A', '#CCCCCC'],
        'min_wobble': 0.05,
        'max_wobble': 0.15,
        'num_blobs': 6
    },
    'Pastel': {
        'background': '#FFF8F0',
        'palette': ['#FFB5A7', '#FCD5CE', '#F8EDEB', '#F9DCC4', '#FEC89A'],
        'min_wobble': 0.1,
        'max_wobble': 0.3,
        'num_blobs': 8
    },
    'Vivid': {
        'background': '#0D0D1A',
        'palette': ['#FF007F', '#7F00FF', '#00F0FF', '#FFE600'],
        'min_wobble': 0.2,
        'max_wobble': 0.5,
        'num_blobs': 7
    }
}

def draw_preset_poster(style_name='Pastel', canvas_size=(8, 10)):
    preset = PRESETS[style_name]
    fig, ax = plt.subplots(figsize=canvas_size)
    ax.set_facecolor(preset['background'])
    ax.axis('off')
    ax.set_xlim(-canvas_size[0]/2, canvas_size[0]/2)
    ax.set_ylim(-canvas_size[1]/2, canvas_size[1]/2)
    ax.set_aspect('equal', adjustable='box')

    for _ in range(preset['num_blobs']):
        color = random.choice(preset['palette'])
        radius = random.uniform(1.0, 3.0)
        wobble = random.uniform(preset['min_wobble'], preset['max_wobble'])
        cx = random.uniform(-canvas_size[0]/3, canvas_size[0]/3)
        cy = random.uniform(-canvas_size[1]/3, canvas_size[1]/3)
        x, y = generate_blob_coordinates(120, radius, wobble, (cx, cy))
        ax.fill(x, y, color=color, alpha=0.75, edgecolor='none')

    plt.title(f"Preset Style Poster: {style_name}", fontsize=16, pad=20)
    return fig

with st.sidebar:
    st.header("Style Settings")
    selected_style = st.selectbox("Choose Preset Style", list(PRESETS.keys()))

st.button("Regenerate Style")
st.pyplot(draw_preset_poster(selected_style))
