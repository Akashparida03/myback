from PIL import Image
from imgbeddings import imgbeddings # NOTE: The class name is lowercase in version 0.1.0
import numpy as np

def embed_image(image: Image.Image) -> list[float]:
    """
    Generates an embedding for a given PIL image using imgbeddings version 0.1.0.
    """
    # The older version of the library uses a lowercase class name
    ibed = imgbeddings() # NOTE: Using the lowercase 'i' to create the instance
    embedding = ibed.to_embeddings(image)
    # The library returns a numpy array, convert it to a standard list of floats
    return embedding[0].tolist()

