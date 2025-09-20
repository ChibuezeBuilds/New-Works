# Flower and Apple Visualization

This project contains Python scripts to create visualizations of a flower and an apple using Matplotlib and NumPy. Each visualization is generated using mathematical plotting techniques and artistic styling to create visually appealing images.

## Prerequisites

To run the scripts, you need the following Python libraries installed:
- `numpy`
- `matplotlib`

You can install them using pip:
```bash
pip install numpy matplotlib
```

## Files

1. **Flower Visualization**
   - **Description**: Generates a flower-like shape using polar coordinates with a sinusoidal pattern to create petals, filled with a pink shade and a yellow center.
   - **Key Features**:
     - Petal shape created using `r = 1 + 0.5 * np.sin(num_petals * theta)`.
     - Customizable number of petals (`num_petals`).
     - Magenta outline, pink fill, and yellow center with an orange edge.
     - Equal aspect ratio and no axes for a clean look.

2. **Apple Visualization**
   - **Description**: Draws a stylized apple with a red body, white highlight, brown stem, and green leaf using Matplotlib's patch and plotting functions.
   - **Key Features**:
     - Red circular body with a white highlight for a glossy effect.
     - Brown stem and green leaf for added detail.
     - Equal aspect ratio and constrained limits for a compact, clean image.

## Usage

1. Ensure you have Python installed along with the required libraries.
2. Copy the provided code into a `.py` file (e.g., `flower.py` for the flower visualization and `apple.py` for the apple visualization).
3. Run the scripts using Python:
   ```bash
   python flower.py
   python apple.py
   ```
4. Each script will display its respective visualization in a Matplotlib window.

## Customization

- **Flower**:
  - Modify `num_petals` to change the number of petals.
  - Adjust colors, linewidth, or alpha values for different visual effects.
  - Change the `s` parameter in `plt.scatter` to resize the flower's center.

- **Apple**:
  - Alter the circle radius or position for the apple body and highlight.
  - Adjust the stem and leaf coordinates for different shapes or sizes.
  - Change colors or z-order for different layering effects.

## Example Output

- **Flower**: A magenta-outlined flower with pink petals and a yellow-orange center.
- **Apple**: A red apple with a white highlight, brown stem, and green leaf.

## Notes

- The scripts use `plt.axis('off')` to remove axes for a cleaner presentation.
- Ensure your Matplotlib backend supports interactive plotting (e.g., TkAgg or Qt5Agg) for proper rendering.
- The visualizations are static but can be saved as images using `plt.savefig('filename.png')` before `plt.show()`.