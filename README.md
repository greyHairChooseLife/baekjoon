

## 입력 받기


```
import sys
num = int(sys.stdin.readline())
arr = [list(sys.stdin.readline().split()) for _ in range(num)]
```


**설명:**

1.  
```
import sys
```
- 표준 입력을 빠르게 읽기 위해 `sys` 모듈을 가져옵니다.

2.  
```
num = int(sys.stdin.readline())
```
- 표준 입력에서 한 줄을 읽어 정수로 변환하여 `num` 변수에 저장합니다.
- 즉, 입력받을 줄의 개수를 의미합니다.

3.  
```
arr = [list(sys.stdin.readline().split()) for _ in range(num)]
```
- 리스트 컴프리헨션을 사용하여, `num`번 반복합니다.
- 각 반복마다 한 줄을 입력받아 공백 기준으로 분리(`split()`)하고, 그 결과를 리스트로 변환합니다.
- 이렇게 만들어진 리스트들을 모아 2차원 리스트 `arr`에 저장합니다.

**예시 입력:**
```
3
a b c
d e f
g h i
```

**실행 결과:**
- `num`은 3이 되고,
- `arr`는 `[['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']]`가 됩니다.


> [!rf]
>
> https://didu-story.tistory.com/451




## 소수찾기

- File Path: a.py, 14:20
  ```python
  def isPrime(nbr):
      if nbr == 2:
          return True
      for i in range(2, nbr // 2 + 1):  # 1보다 크고 자기자신보다 작은 수들
          if nbr % i == 0:  # 그중에 나눠떨어지는게 있으면(약수) 소수가 아니지.
              return False
      return True
  ```


