import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="03. Interactive Generative Poster", layout="centered")
st.title("③ Interactive Generative Poster")

PALETTES = {
    'Neon': ['#FF007F', '#7F00FF', '#00F0FF', '#FFE600'],
    'Earthy': ['#264653', '#2A9D8F', '#E9C46A', '#F4A261'],
    'Monochrome': ['#1A1A1A', '#4A4A4A', '#8A8A8A', '#CCCCCC']
}

def generate_blob_points(cx, cy, radius, wobble, num_points=200):
    angles = np.linspace(0, 2 * np.pi, num_points)
    r_variation = radius * (1 + wobble * np.sin(5 * angles) * np.cos(3 * angles))
    return cx + r_variation * np.cos(angles), cy + r_variation * np.sin(angles)

def draw_blob_pattern(layers, wobble, palette_name):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_aspect('equal')
    ax.axis('off')
    palette = PALETTES[palette_name]

    for i in range(layers, 0, -1):
        radius = i * 0.2
        color = palette[i % len(palette)]
        x, y = generate_blob_points(0, 0, radius, wobble)
        ax.fill(x, y, color=color, alpha=0.7, edgecolor='none')

    ax.set_title(f"Interactive Generative Canvas ({palette_name})", fontsize=12, pad=10)
    return fig

with st.sidebar:
    st.header("Interactive Controls")
    layers = st.slider("Layers", 1, 10, 5)
    wobble = st.slider("Wobble", 0.0, 0.8, 0.2, 0.05)
    palette_name = st.selectbox("Palette", list(PALETTES.keys()))

st.pyplot(draw_blob_pattern(layers, wobble, palette_name))
