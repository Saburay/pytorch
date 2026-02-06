import torch
import torchvision

from torchvision.datasets import ImageFolder
from torch.utils.data import Dataset, dataloader, random_split


import os
import json
import numpy as np
import matplotlib.pyplot as plt

from PIL import Image
import struct
import sys

from array import array
from os import path

train_dataset = torchvision.datasets.MNIST(root='/content/sample/data/', train=True, download=True)
test_dataset = torchvision.datasets.MNIST(root='/content/sample/data/', train=False, download=True)