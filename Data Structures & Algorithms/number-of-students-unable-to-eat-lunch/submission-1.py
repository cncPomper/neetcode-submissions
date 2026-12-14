class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        q = deque(students)
        p = deque(sandwiches)
        skip = 0
        
        while p and skip < len(q):
            if q[0] == p[0]:
                q.popleft()
                p.popleft()
                skip = 0
            else:
                q.append(q.popleft())
                skip += 1

        return len(p)