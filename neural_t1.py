import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

filepath = "digit-recognizer/train.csv"

train = pd.read_csv(filepath)

def show_image(filepath,label):
    image = train.iloc[label, 1:].values
    image = image.reshape(28, 28)

    plt.imshow(image, cmap="gray")
    plt.title(f"Label: {train.iloc[0, 0]}")
    plt.axis("off")
    plt.show() 

# image = train.iloc[0, 1:].values
# image = image.reshape(28, 28)


def input_layer(image_grid):
    return image_grid

def h_l1(no_nodes = 128):
    nodes = np.array([0 for x in range(nodes)])
    return nodes

def h_l2(no_nodes = 16):
    nodes = np.array([ 0 for x in range(nodes)])
    
def nodes(image_grid):
    pass




