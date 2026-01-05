if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    
    for _ in range(n):
        if name == query_name:
             scores = student_marks[name]
             scores /=3
    
    print(scores)         