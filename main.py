from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    # 숫자와 그 숫자의 인덱스를 저장할 딕셔너리
    # {숫자: 인덱스} 형태
    prev_map = {} 
    
    for i, n in enumerate(nums):
        # target을 만들기 위해 필요한 '짝꿍' 숫자를 계산
        diff = target - n
        
        # 만약 짝꿍 숫자가 이미 딕셔너리에 있다면, 정답 발견!
        if diff in prev_map:
            return [prev_map[diff], i]
        
        # 현재 숫자를 딕셔너리에 저장하고 다음 숫자로 이동
        prev_map[n] = i
        
    return [] # 문제 조건상 항상 답이 존재하므로 실제로는 실행되지 않음
