def pascal_triangle(n: int) -> list:
    if n <= 0:
        return []
    if n == 1:
        return [[1]]
    p = pascal_triangle(n - 1)
    last_row = p[-1]
    middle = []
    for i in range(len(last_row) - 1):
        middle.append(last_row[i] + last_row[i + 1])
    new_row = [1] + middle + [1]
    return p + [new_row]
if __name__ == "__main__":
    result = pascal_triangle(5)
    for row in result:
        print(row)