class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for s in strs:
            key = "".join(sorted(s))
            result[key].append(s)
        
        answer = []
        for key, values in result.items():
            answer.append(values)
        
        return answer


