#!/usr/bin/env python3
"""KD-Tree for spatial search — zero-dep."""
import math

class KDNode:
    def __init__(self, point, axis, left=None, right=None):
        self.point=point; self.axis=axis; self.left=left; self.right=right

def build_kdtree(points, depth=0):
    if not points: return None
    k=len(points[0]); axis=depth%k
    points.sort(key=lambda p:p[axis]); mid=len(points)//2
    return KDNode(points[mid],axis,build_kdtree(points[:mid],depth+1),build_kdtree(points[mid+1:],depth+1))

def dist(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))

def nearest(root, target, best=None, best_dist=float('inf')):
    if not root: return best,best_dist
    d=dist(root.point,target)
    if d<best_dist: best=root.point; best_dist=d
    diff=target[root.axis]-root.point[root.axis]
    close=root.left if diff<0 else root.right
    far=root.right if diff<0 else root.left
    best,best_dist=nearest(close,target,best,best_dist)
    if abs(diff)<best_dist: best,best_dist=nearest(far,target,best,best_dist)
    return best,best_dist

def range_search(root, center, radius, results=None):
    if results is None: results=[]
    if not root: return results
    if dist(root.point,center)<=radius: results.append(root.point)
    diff=center[root.axis]-root.point[root.axis]
    if diff-radius<=0: range_search(root.left,center,radius,results)
    if diff+radius>=0: range_search(root.right,center,radius,results)
    return results

if __name__=="__main__":
    import random; random.seed(42)
    points=[(random.uniform(0,100),random.uniform(0,100)) for _ in range(20)]
    tree=build_kdtree(list(points))
    target=(50,50)
    nn,d=nearest(tree,target)
    print(f"Nearest to {target}: {nn} (dist={d:.2f})")
    nearby=range_search(tree,target,20)
    print(f"Within radius 20: {len(nearby)} points")
    # Verify
    brute=sorted(points,key=lambda p:dist(p,target))
    print(f"Brute force nearest: {brute[0]} (dist={dist(brute[0],target):.2f})")
