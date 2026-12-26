class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        

        que = deque([(beginWord, 1)])

        visited = set()

        wordListSet = set(wordList) #For fast lookup

        while que:

            word, count = que.popleft()

            if word == endWord:

                return count

            if word in visited:
                continue

            visited.add(word)

            for i in range(len(word)):

                for c in 'abcdefghijklmnopqrstuvwxyz':

                    new_word = word[:i] + c + word[i+1:]

                    if new_word in wordListSet and new_word not in visited: 

                        que.append((new_word, count+1))

        return 0



