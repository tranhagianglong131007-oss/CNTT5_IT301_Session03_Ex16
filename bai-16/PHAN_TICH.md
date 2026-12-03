# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` |n (int): tổng số hộp , k (int): số hộp cần chọn |số cách chọn k hộp từ n hộp | |
| `choose_count_v2(n, k)` |n (int): tổng số hộp , k (int): số hộp cần chọn |số cách chọn k hộp từ n | |
| `prize_message(n, k)` |n (int): tổng số hộp , k (int): số hộp cần chọn |Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn | |

## 2. Giải pháp 1

Ý tưởng:
Áp dụng đệ quy thuần theo công thức Pascal bằng cách xét hộp cuối cùng trong n hộp: hoặc chọn hộp này (còn phải chọn k - 1 hộp trong n - 1 hộp còn lại), hoặc bỏ qua hộp này (phải chọn đủ k hộp trong n - 1 hộp còn lại). Tổng số cách bằng tổng số cách của hai trường hợp đó.
Minh họa trên ví dụ ở mục 1:
(n = 5, k = 2):

choose(5, 2) = choose(4, 1) + choose(4, 2)
choose(4, 1) = choose(3, 0) + choose(3, 1) = 1 + 3 = 4
choose(4, 2) = choose(3, 1) + choose(3, 2) = 3 + 3 = 6

Kết quả: 4 + 6 = 10 cách.

Mã giả:
Hàm choose_count_v1(n, k):
    Nếu k < 0 hoặc k > n: trả về 0
    Nếu k == 0 hoặc k == n: trả về 1
    Trả về choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:
    Trường hợp cơ sở: Khi k < 0 hoặc k > n trả về 0; khi k == 0 hoặc k == n trả về 1.
    Phần ghép từ kết quả nhỏ hơn: Cộng kết quả hai bài toán con choose_count_v1(n - 1, k - 1) +  choose_count_v1(n - 1, k).
    Mỗi lần gọi tiến về cơ sở thế nào: Mỗi lần gọi đệ quy giảm tham số n đi 1 (n - 1), thu hẹp khoảng cách về điều kiện dừng k == 0 hoặc k == n.
    Độ sâu call stack lớn nhất: Bằng n (ví dụ với n = 5, ngăn xếp sâu tối đa 5 tầng).
## 3. Giải pháp 2

Ý tưởng:
Sử dụng quy hoạch động với một mảng một chiều dp độ dài k + 1 để xây dựng từng hàng của tam giác Pascal từ hàng 1 đến hàng n. Ở mỗi hàng i, cập nhật dp từ phải sang trái theo công thức dp[j] = dp[j] + dp[j - 1], đồng thời tận dụng tính đối xứng C(n, k) = C(n, n - k) để giảm một nửa số cột cần tính.

Minh họa trên ví dụ ở mục 1 (n = 5, k = 2):
Khởi tạo dp = [1, 0, 0].
Hàng i = 1: [1, 1, 0]
Hàng i = 2: [1, 2, 1]
Hàng i = 3: [1, 3, 3]Hàng i = 4: [1, 4, 6]
Hàng i = 5: [1, 5, 10] Trả về dp[2] = 10.

Mã giả:
Hàm choose_count_v2(n, k):
    Nếu k < 0 hoặc k > n: trả về 0
    Nếu k == 0 hoặc k == n: trả về 1
    Nếu k > n - k: gán k = n - k
    Tạo mảng dp gồm k + 1 phần tử 0, gán dp[0] = 1
    Lặp i từ 1 đến n:
        Lặp j giảm dần từ min(i, k) về 1:
            dp[j] = dp[j] + dp[j - 1]
    Trả về dp[k]
Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:

## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| | | | | |

Phiên bản Python và máy đo:

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | | |
| Bộ nhớ phụ, kể cả call stack (Big-O) | | |
| Kết quả đo | | |
| Dễ đọc, dễ bảo trì | | |
| Phù hợp với bối cảnh | | |

Giải pháp được chọn và lý do:

## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| | | |

Bài toán con bị tính lặp lại; tổng số lời gọi:
