import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random
from matplotlib.colors import to_hex

st.set_page_config(page_title="Generative Poster", layout="centered")
st.title("Generative Organic Blobs Poster")

def generate_random_palette(num_colors):
    """Generates a list of random hexadecimal color codes."""
    palette = []
    for _ in range(num_colors):
        r, g, b = random.random(), random.random(), random.random()
        palette.append(to_hex((r, g, b)))
    return palette

def generate_blob_coordinates(num_points=100, base_radius=1.0, wobble_factor=0.2, center=(0, 0)):
    """Generates x, y coordinates for a single organic blob shape."""
    angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
    radii = base_radius + base_radius * wobble_factor * (np.random.rand(num_points) - 0.5) * 2
    x_coords = center[0] + radii * np.cos(angles)
    y_coords = center[1] + radii * np.sin(angles)
    return x_coords, y_coords

def draw_poster(
    num_blobs=7,
    min_radius=1.0,
    max_radius=4.0,
    min_wobble=0.2,
    max_wobble=0.7,
    num_points_per_blob=150,
    canvas_size=(8, 12),
    background_color='#F8F8FF'
):
    palette = generate_random_palette(num_colors=num_blobs)
    fig, ax = plt.subplots(figsize=canvas_size)
    ax.set_facecolor(background_color)
    ax.axis('off')
    ax.set_xlim(-canvas_size[0]/2, canvas_size[0]/2)
    ax.set_ylim(-canvas_size[1]/2, canvas_size[1]/2)
    ax.set_aspect('equal', adjustable='box')

    shuffled_indices = list(range(num_blobs))
    random.shuffle(shuffled_indices)

    for i in shuffled_indices:
        color = palette[i]
        radius = random.uniform(min_radius, max_radius)
        wobble = random.uniform(min_wobble, max_wobble)
        center_x = random.uniform(-canvas_size[0]/3, canvas_size[0]/3)
        center_y = random.uniform(-canvas_size[1]/3, canvas_size[1]/3)

        x, y = generate_blob_coordinates(num_points_per_blob, radius, wobble, (center_x, center_y))
        ax.fill(x, y, color=color, alpha=0.7, edgecolor='none')

    plt.title("Generative Organic Blobs Poster", fontsize=16, pad=20)
    return fig  # plt.show() 대신 fig를 반환합니다.

# 사이드바에서 조절할 수 있는 기능 (선택)
with st.sidebar:
    st.header("Poster Settings")
    num_blobs = st.slider("Number of Blobs", 3, 15, 7)
    max_wobble = st.slider("Max Wobble", 0.1, 1.0, 0.7, 0.05)
    bg_color = st.color_picker("Background Color", "#F8F8FF")

# 버튼 누를 때마다 새로운 포스터 생성
if st.button("Generate New Poster"):
    fig = draw_poster(num_blobs=num_blobs, max_wobble=max_wobble, background_color=bg_color)
    st.pyplot(fig)
else:
    # 처음 접속했을 때도 바로 하나 보이도록 출력
    fig = draw_poster(num_blobs=num_blobs, max_wobble=max_wobble, background_color=bg_color)
    st.pyplot(fig)
