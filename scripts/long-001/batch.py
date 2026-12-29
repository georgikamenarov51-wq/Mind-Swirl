import json,sys,collections
from multiprocessing import Pool
from sims import games
if __name__=='__main__':
    with Pool(2) as p: r=p.map(games,range(1,int(sys.argv[1])+1),chunksize=10)
    json.dump(r,open('runs.json','w'))
