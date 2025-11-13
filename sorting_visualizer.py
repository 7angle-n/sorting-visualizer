import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import time

placeholder = st.empty()

def_col = 'green'

def visualize(x_pos, values, placeholder, name, highlight_indices=None, swap_indices=None):
    fig, ax = plt.subplots(figsize=(2,2))
    colors = [def_col] * len(values)
    if highlight_indices is not None:
        for idx in highlight_indices:
            colors[idx] = 'orange'
    if swap_indices is not None:
        for idx in swap_indices:
            colors[idx] = 'red'
    ax.bar(x_pos, values, color=colors)
    ax.axis('off')
    ax.set_ylim(0, max(values) * 1.2)
    ax.set_title(f'Sorting Visualization: {name}', fontsize=14, pad=20)
    for i, rect in enumerate(ax.patches):
        height = rect.get_height()
        ax.text(rect.get_x() + rect.get_width() / 2., height + 1,
                f'{values[i]}', ha='center', va='bottom',
                fontsize=12, fontweight='bold')
    placeholder.pyplot(fig, clear_figure=True)


class Sorting:
    def __init__(self, name, values):
        self.values = values
        self.name = name
        self.x_pos = np.arange(len(self.values))

    def bubble_sort(self):
        arr = self.values.copy()
        n = len(arr)
        for i in range(n - 1):
            for j in range(n - 1 - i):
                visualize(self.x_pos, arr, placeholder, self.name, highlight_indices=[j, j+1])
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    visualize(self.x_pos, arr, placeholder, self.name, swap_indices=[j, j+1])
                time.sleep(0.5)
        visualize(self.x_pos, arr, placeholder, self.name)
        return arr

    def selection_sort(self):
        arr = self.values.copy()
        n = len(arr)
        for i in range(n - 1):
            min_idx = i
            for j in range(i + 1, n):
                visualize(self.x_pos, arr, placeholder, self.name, highlight_indices=[i, j])
                if arr[j] < arr[min_idx]:
                    min_idx = j
                time.sleep(0.5)
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            visualize(self.x_pos, arr, placeholder, self.name, swap_indices=[i, min_idx])
            time.sleep(0.5)
        visualize(self.x_pos, arr, placeholder, self.name)
        return arr

    def insertion_sort(self):
        arr = self.values.copy()
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and key < arr[j]:
                arr[j + 1] = arr[j]
                visualize(self.x_pos, arr, placeholder, self.name, highlight_indices=[j, j+1])
                time.sleep(0.5)
                j -= 1
            arr[j + 1] = key
            visualize(self.x_pos, arr, placeholder, self.name, swap_indices=[j+1])
            time.sleep(0.5)
        visualize(self.x_pos, arr, placeholder, self.name)
        return arr

st.title("🔍 Sorting Algorithm Visualizer")

values_input = st.text_input("Enter numbers separated by commas:", "15, 24, 8, 30, 22")
values = np.array([int(x.strip()) for x in values_input.split(",")])
algo = st.selectbox("Choose sorting algorithm", ["Bubble Sort", "Selection Sort", "Insertion Sort"])

if st.button("Run Visualization"):
    sorter = Sorting(name=algo, values=values)
    if algo == "Bubble Sort":
        sorted_values = sorter.bubble_sort()
    elif algo == "Selection Sort":
        sorted_values = sorter.selection_sort()
    else:
        sorted_values = sorter.insertion_sort()

    st.success(f"✅ Sorted array: {sorted_values}")
