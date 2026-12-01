import os
import time
from collections import defaultdict

def main(part):

    counts = defaultdict(int)
    dir_path = os.path.dirname(os.path.realpath(__file__))
    with open(f"{dir_path}/input.txt", "r") as f:
        while(len(line := f.readline().strip()) != 0):
            counts[int(line)] += 1
        sorted_counts = list({key: value for key,
                         value in sorted(counts.items(),
                                         key=lambda item: item[1])})
    if part == 1:
        return(sorted_counts[-1]*sorted_counts[-2]*sorted_counts[-3])
    else:
        return(sorted_counts[0]*sorted_counts[1]*sorted_counts[2])

if __name__ == "__main__":
    start_time = time.time()
    print(f"Part 1 solution: {main(1)}")
    print("Part 1 finished in %s seconds" % (time.time() - start_time))
    mid_time = time.time()
    print(f"Part 2 solution: {main(2)}")
    print("Part 2 finished in %s seconds" % (time.time() - mid_time))