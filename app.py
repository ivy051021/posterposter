import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title='04. 3D-like Generative Poster', layout='centered')
st.title('④ 3D-like Generative Poster with 2D Tricks')

def create_blob(center_x, center_y, radius, num_points=100, irregularity=0.2):
    angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
    radii = radius + irregularity * radius * (np.random.rand(num_points) - 0.5)
    x = center_x + radii * np.cos(angles)
    y = center_y + radii * np.sin(angles)
    return x, y

def generate_poster_plot(num_blobs_input, irregularity_factor=0.2):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect('equal')
    ax.set_facecolor('#f0f0f0')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')

    colors = ['#FF0000', '#0000FF', '#FFFF00', '#00FF00', '#FF7F00', '#9400D3']
    blobs_data = []
    for i in range(num_blobs_input):
        blobs_data.append({
            'center_x': np.random.uniform(1.5, 8.5),
            'center_y': np.random.uniform(1.5, 8.5),
            'radius': np.random.uniform(0.8, 2.0),
            'color': np.random.choice(colors),
            'zorder': i * 2
        })

    blobs_data.sort(key=lambda b: b['center_y'])

    for blob_info in blobs_data:
        current_irregularity = max(0.05, np.random.uniform(irregularity_factor - 0.1, irregularity_factor + 0.1))
        blob_x, blob_y = create_blob(
            blob_info['center_x'], blob_info['center_y'], blob_info['radius'], irregularity=current_irregularity
        )
        shadow_offset_x = np.random.uniform(0.02, 0.08)
        shadow_offset_y = np.random.uniform(-0.02, -0.08)
        ax.fill(blob_x + shadow_offset_x, blob_y + shadow_offset_y, color='black', alpha=0.2, zorder=blob_info['zorder'])
        ax.fill(blob_x, blob_y, color=blob_info['color'], zorder=blob_info['zorder'] + 1, edgecolor=None, linewidth=0)

    plt.title(f'Generative Poster with {num_blobs_input} Random Blobs and Shadows', fontsize=14)
    return fig

with st.sidebar:
    st.header('Poster Settings')
    num_blobs_slider = st.slider('Number of Blobs', min_value=1, max_value=10, value=4, step=1)
    irregularity_slider = st.slider('Irregularity', min_value=0.0, max_value=0.5, value=0.2, step=0.05)

st.button('Generate Poster')
st.pyplot(generate_poster_plot(num_blobs_slider, irregularity_slider))
