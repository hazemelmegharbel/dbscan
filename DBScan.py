import numpy as np
import pandas as pd


class DBScan():
    def __init__(self, min_points=200,  eps=55.62):
        self.min_points= min_points
        self.eps=eps
        self.core_pts=None
        self.clustering=np.empty(4532)
        self.clustering.fill(-2)

    def check_core(self,X,index):
        """
        Check if the neighbourhood of X[index] >= min_pts and that every point in the neighbourhood has distance <= eps
        :param X: Data
        :param index: location of object to be checked
        :return: true or false
        """
        object_arr = np.empty((0,100))
        object_arr = np.vstack((object_arr,X[index]))
        distmatrix=self.get_dist(object_arr,X)[0]
        neighbourhood=np.where(distmatrix<=self.eps)[0]
        if len(neighbourhood)>=self.min_points:
        #neighbors, core?, border?, noise?
            return (neighbourhood,True, False,False)
        elif len(neighbourhood)>0 and len(neighbourhood)< self.min_points:
            return (neighbourhood,False, True, False)
        else:
            return (neighbourhood, False, False, True)


    def fit(self, X:np.ndarray):
        """
        Do algorithm here
        :param X: Data
        :return: cluster labels
        """
        cluster_label=0
        for i in range(X.shape[0]):
            neighbourhood, isCore, isBorder, isNoise=self.check_core(X,i)
            if self.clustering[i]==-2:
                if isCore==True:
                    #Determine all density reachable object from object i w.r.t eps and min_points. They get assigned current cluster_label
                    if(self.Expand_Cluster(X,i,cluster_label)==True):
                        cluster_label+=1
        print(cluster_label)
        return self.clustering


    # TODO
    def Expand_Cluster(self,X: np.ndarray,o: int ,cluster_label:int):
        N, N_distances, j, pos=self.regionQuery(X,X[o])
        if N.shape[0]<self.min_points:
            self.clustering[o]=-1
            return False
        else:
            for i in range(len(pos)):
                self.clustering[pos[i]]=cluster_label
            N=np.delete(N,j,axis=0)
            while N.shape[0]!=0:
                currentP=N[0]
                neigh, neigh_distances, ind, pos_P=self.regionQuery(X,currentP)
                if(neigh.shape[0]>=self.min_points):
                    for i in range(neigh.shape[0]):
                        resultP=neigh[i]
                        if self.clustering[pos_P[i]]==-1 or self.clustering[pos_P[i]]==-2:
                            if self.clustering[pos_P[i]]==-2:
                                np.vstack((N, X[pos_P[i]]))
                            self.clustering[pos_P[i]] = cluster_label
                N=np.delete(N,0,axis=0)
            return True

    # TODO
    def regionQuery(self,X: np.ndarray,o: np.ndarray):
        # The purpose of this is to get the epsilon neighbourhood of a point. Used lots in Expand_Cluster. Must be reasonably efficient
        o_arr=np.empty((0,100))
        o_arr=np.vstack((o_arr,o))
        dist_mat=self.get_dist(o_arr,X)[0]
        pos=np.where(dist_mat<=self.eps)[0]
        pos_o_in_neighbours=-1
        for j in range(len(pos)):
            k=pos[j]
            item=dist_mat[k]
            if(item==0.0):
                pos_o_in_neighbours=j
                break
        #pos is the array of positions relative to X of the neighbours of the object o in question, pos_o_in_neighbours
        #is the position of o relative to the array of its neighbours
        return X[pos], dist_mat, pos_o_in_neighbours, pos



    def get_dist(self,X1: np.ndarray,X2:np.ndarray):
        mat = np.empty((0, X1.shape[0]))
        for i in range(X2.shape[0]):
            # working over the columns for efficiency- row is the distance of a single centroid to the entire dataset
            # loop over the array of centroids to get each centroid distance!
            row = np.sqrt(np.sum(np.square(np.subtract(X1, X2[i])), axis=1))
            mat = np.vstack((mat, row))
        mat = np.transpose(mat)
        return mat

