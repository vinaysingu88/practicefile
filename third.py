# def StringChallenge(strArr):

#     s = strArr[0]
#     rows = int(strArr[1])

#     # if rows >= length
#     if rows >= len(s):
#         return s

#     # create rows
#     arr = [""] * rows

#     row = 0
#     down = True

#     # zig-zag fill
#     for ch in s:
#         arr[row] += ch

#         if row == 0:
#             down = True
#         elif row == rows - 1:
#             down = False

#         if down:
#             row += 1
#         else:
#             row -= 1

#     # combine rows
#     return "".join(arr)


# # Examples
# print(StringChallenge(["coderbyte", "3"]))   # creoebtdy
# print(StringChallenge(["cat", "5"]))         # cat
# print(StringChallenge(["kaamvjjfl", "4"]))   # kjafavlm
def ans(s):
    for i in range(len(s)):
        if s[i].isalpha():
            if i==0 or i==len(s)-1:
                return False
            elif s[i-1]!='+' or s[i+1]!='+':
                return False
    return True
s='f'
print(ans(s))