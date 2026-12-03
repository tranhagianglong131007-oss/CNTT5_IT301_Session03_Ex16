"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):

    # Bẫy 2: k nằm ngoài khoảng hợp lệ [0, n]
    if k < 0 or k > n:
        return 0

    # Bẫy 1 (Trường hợp cơ sở): chọn 0 ô hoặc chọn tất cả n ô có đúng 1 cách
    if k == 0 or k == n:
        return 1

    # Phần ghép: chọn ô cuối cùng hoặc không chọn ô cuối cùng
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


def choose_count_v2(n, k):
    # Bẫy 2: k nằm ngoài khoảng hợp lệ [0, n]
    if k < 0 or k > n:
        return 0

    # Bẫy 1: chọn 0 ô hoặc chọn tất cả n ô có đúng 1 cách
    if k == 0 or k == n:
        return 1

    # Tận dụng tính đối xứng C(n, k) == C(n, n - k) để giảm một nửa số cột cần tính
    if k > n - k:
        k = n - k

    # Mảng dp lưu giá trị của hàng hiện tại trong tam giác Pascal
    dp = [0] * (k + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        # Xác định cột lớn nhất cần cập nhật ở hàng thứ i
        if i < k:
            upper_bound = i
        else:
            upper_bound = k

        # Cập nhật từ phải sang trái để không ghi đè giá trị của hàng trước
        for j in range(upper_bound, 0, -1):
            dp[j] = dp[j] + dp[j - 1]

    return dp[k]


@lru_cache(maxsize=None)
def prize_message(n, k):

    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."


    if k > n:
        return "Không đủ ô: cần chọn " + str(k) + " ô nhưng chỉ có " + str(n) + " ô."

    ways = choose_count_v2(n, k)
    return "Có " + str(ways) + " cách chọn " + str(k) + " ô trong " + str(n) + " ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))