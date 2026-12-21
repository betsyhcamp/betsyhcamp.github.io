# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.8
#   kernelspec:
#     display_name: test
#     language: python
#     name: python3
# ---

# %% [markdown]
# ---
# title: "This is a third test post"
# date: 2023-12-18
# tags: ["initial post", "jupyter", "math"]
# series: ["Themes Guide"]
# math: mathjax
# draft: false
# ---

# %%
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# %%
# Rendered as code and resulting print to console rendered
print('test')

# %%
# Construct basic dataframe and print out characteristics
df = pd.DataFrame({'a':[1, 2, 3, 4, 4.5, 2.5]})
df.info()
print(df.head())

# %%
# Make a test plot
plt.plot(df.index, df['a'], marker='o')
plt.show()

# %% [markdown]
# # Test header
# This is some text in a markdown cell. The following equation for a line $y=mx+b$ should be in LaTeX font.

# %% [markdown]
# Add another markdown cell and include an image:
# ![image here](./images/mtcars_graph_screenshot.png)

# %% [markdown]
# Note that after completing work on the present notebook (`index.ipynb`), 
# convert the Jupyter notebook into a Markdown (`.md`) file using the following command:
# ```bash
# jupyter nbconvert --to markdown index.ipynb
# ```    

# %% [markdown]
#
