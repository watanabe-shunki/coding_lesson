# import string

# def get_excel_style_label(index: int) -> str:
#     """
#     1-based index を Excel スタイルの列ラベルに変換
#     例: 1 -> 'A', 26 -> 'Z', 27 -> 'AA', 52 -> 'AZ'
#     """
#     result = ""
#     while index > 0:
#         index -= 1  # 0-based に補正
#         result = string.ascii_uppercase[index % 26] + result
#         index //= 26  # 左の桁に進む
#     return result

# # --- 使用例 ---
# word_index = input()
# for i in range(1, int(word_index) + 1):
#     print(f"{i} -> {get_excel_style_label(i)}")

crry_rice = input() # 6
inputs = input().split() # C C R C R R

crries = [(idx, val) for idx, val in enumerate(inputs) if val == "R"]
rices = [(idx, val) for idx, val in enumerate(inputs) if val == "C"]

pairs = []
for i in range(min(len(crries), len(rices))):
        print("Rが出力",crries[i][1])
        print("インデックスが出力：",crries[i][0])
        pairs.append((crries[i][0], rices[i][0]))

print(len(pairs))
for c_idx, r_idx in pairs:
    print(f"{r_idx+1} {c_idx+1}")