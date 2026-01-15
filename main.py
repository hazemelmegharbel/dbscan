from sklearn.neighbors import NearestNeighbors
from matplotlib import pyplot as plt
import numpy as np
import pandas as pd
import anndata
import scanpy as sc
import numpy as np
from sklearn.decomposition import PCA as pca
from DBScan import DBScan
from sklearn.cluster import DBSCAN
import argparse



def read_data(data_path):
    return anndata.read_csv(data_path)

def preprocess_data(adata: anndata.AnnData, scale :bool=True):
    """Preprocessing dataset: filtering genes/cells, normalization and scaling."""
    sc.pp.filter_cells(adata, min_counts=5000)
    sc.pp.filter_cells(adata, min_genes=500)

    sc.pp.normalize_per_cell(adata, counts_per_cell_after=1e4)
    adata.raw = adata

    sc.pp.log1p(adata)
    if scale:
        sc.pp.scale(adata, max_value=10, zero_center=True)
        adata.X[np.isnan(adata.X)] = 0

    return adata


def PCA(X, num_components: int):
    return pca(num_components).fit_transform(X)

def visualize_cluster(x, y, clustering):
    plt.scatter(x,y, c=clustering, marker='.', alpha=1)
    plt.savefig('task4.png')

if __name__ == '__main__':
    heart = read_data('Heart-counts copy.csv')
    heart = preprocess_data(heart)
    X = PCA(heart.X, 100)
    X2=PCA(heart.X, 2)
    dbscan=DBScan()
    clusters=dbscan.fit(X)
    print("DBScan process complete")
    print(clusters)
    visualize_cluster(X2[:,0],X2[:,1],clusters)





# See PyCharm help at https://www.jetbrains.com/help/pycharm/
