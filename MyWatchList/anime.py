import json, os

currentDir = os.getcwd()
animeListPath = os.path.join(currentDir, "anime.json")

if os.path.isfile(animeListPath):
    with open(animeListPath, 'r') as f:
        animeList = json.loads(f.read())
        f.close()
else:
    animeList = {}

def add(name, *genre): animeList[name] = list(genre)

def remove(name): del animeList[name]

def _reprAnim(name):
    print(name, ':', end=' ')
    for g in animeList[name][:-1]: print(g+',', end=' ')
    print(animeList[name][-1])

def show():
    for name in animeList.keys():
        _reprAnim(name)

def filter(*genre):
    genre = set(genre)
    # filteredList = []
    for name in animeList.keys():
        if (genre.issubset(set(animeList[name]))):
            # filteredList.append([name, *animeList[name]])
            _reprAnim(name)

def fromFile(path):
    with open(path, 'r') as f:
        for ln in f.read().split('\n'):
            name, genre = ln.split(' : ')
            genre = genre.split(', ')
            animeList[name] = genre
        f.close()

def saveList():
    with open(animeListPath, 'w') as f:
        f.write(json.dumps(animeList, indent=4))
        f.close()

def quit():
    print("saving...")
    saveList()
    print("saved successfully!")
    print("Quitting")
    exit()

def main():
    while True:
        cmd = input("<MWL>>> ")
        exec(cmd)

# main()

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        j: int = -1
        
        # if len(s) == 0: return True

        # for i in t:
        #     if s[j] == i:
        #         j += 1
        #         if j == len(s): return True

        for i in s:
            j = t.find(i, j+1)
            print(j, i)
            if j < 0: return False

Solution().isSubsequence("abc", "ahbgdc")