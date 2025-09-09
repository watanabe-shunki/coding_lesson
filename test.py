next_turn = "A"
"""
入力値
6
12
14
15
26
27
28
5
12
13
14
15
27
"""
group_a = {int(input()) for _ in range(int(input()))}
group_b = {int(input()) for _ in range(int(input()))}

for i in range(1, 32):
    if i in group_a and i in group_b:
        print(next_turn)
        next_turn = "B" if next_turn == "A" else "A"
    elif i in group_a:
        print("A")
    elif i in group_b:
        print("B")
    else:
        print("x")