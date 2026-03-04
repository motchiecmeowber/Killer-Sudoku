# Killer Sudoku - A* Algorithm

## Giới thiệu về Killer Sudoku

**Killer Sudoku** là một biến thể nâng cao của trò chơi Sudoku truyền thống, kết hợp các yếu tố của toán học (phép cộng) và logic. Đây là một bài toán tối ưu hóa ràng buộc.

### Quy tắc trò chơi
Để giải một bảng Killer Sudoku, người chơi (hoặc thuật toán) phải thỏa mãn đồng thời 3 nhóm ràng buộc:

1.  **Ràng buộc Sudoku cơ bản**: Mọi hàng, cột và vùng con (subgrid) phải chứa các số từ 1 đến $N$ mà không được lặp lại.
2.  **Ràng buộc về Lồng (Cage)**: Các ô được nhóm lại thành các vùng bao quanh bởi nét đứt gọi là "lồng". Tổng các số bên trong một lồng phải chính xác bằng **con số tổng (target sum)** được ghi ở góc lồng.
3.  **Ràng buộc không lặp lại trong lồng**: Một con số không được xuất hiện nhiều hơn một lần trong cùng một lồng, ngay cả khi quy tắc hàng/cột không bị vi phạm.

### Tại sao lại dùng thuật toán A*?
Killer Sudoku có không gian tìm kiếm lớn hơn nhiều so với Sudoku thông thường do các ràng buộc về tổng. Dự án này sử dụng thuật toán **Tìm kiếm A*** để tìm lời giải tối ưu:

* **Hàm Heuristic ($h(n)$)**: Ước lượng độ phức tạp còn lại dựa trên số lượng ô trống, giúp thuật toán ưu tiên các nhánh tiềm năng.
* **Chiến thuật MRV (Minimum Remaining Values)**: Hệ thống sẽ tự động phân tích và chọn điền vào ô có "ít lựa chọn nhất" trước (ô bị ràng buộc chặt nhất bởi cả hàng, cột và lồng), giúp cắt tỉa các nhánh sai từ sớm.
* **Kiểm tra ràng buộc tức thời**: Mỗi bước đi đều được kiểm tra tính hợp lệ về tổng lồng để đảm bảo không lãng phí thời gian duyệt các trạng thái không khả thi.

## Cấu trúc thư mục
```
Killer Sudoku/
├── input/
├── output/
├── src/
│   ├── main.py          # Thực thi cho chế độ Terminal/Batch processing
│   ├── gui_main.py      # Thực thi cho chế độ Giao diện đồ họa (GUI)
│   ├── benchmark.py     # Đo lường và so sánh hiệu suất tổng thể
│   ├── solver.py        # Hiện thực thuật toán AStarSolver
│   ├── board.py         # Định nghĩa cấu trúc Bảng (Board) và Lồng (Cage)
│   ├── heuristic.py     # Tính toán giá trị Heuristic
│   ├── utils.py         # Các hàm kiểm tra tính hợp lệ (luật Sudoku & Killer)
│   ├── visualizer.py    # Xử lý đồ họa Pygame (vẽ lưới, nét đứt lồng, thông tin)
└── README.md
```

## Cài đặt môi trường
1. Cài đặt Python 3.10 trở lên

2. Cài đặt thư viện pygame:
```bash
pip install pygame
```

## Chạy chương trình chính
1. Để quan sát quá trình giải (GUI):
```bash
python src/gui_main.py
```
* SPACE: Bắt đầu quá trình giải
* P: Tạm dừng hoặc tiếp tục
* UP/DOWN: Điều chỉnh tốc độ
* ESC: Thoát
2. Để giải hàng loạt và lưu kết quả (CLI):
```bash
python src/main.py
```
3. Để xem bảng so sánh hiệu suất:
```bash
python src/benchmark.py
```

## Định dạng file input (`input/`)
Các file cấu đố cần tuân thủ cấu trúc sau:
1. Dòng 1: Kích thước bảng (vd: `9 9`)
2. N dòng tiếp theo: Bảng Sudoku (0 đại diện cho ô trống)
3. Dòng N + 1: Số lượng lồng
4. Các dòng còn lại: `Tổng_mục_tiêu Tọa_độ_ô_1 Tọa_độ_ô_2 ...` (Tọa dộ dạng `hàng, cột`)

## Kết quả và Đánh giá hiệu năng

### 1. Kết quả đầu ra (Output)
Sau khi thực hiện giải bằng `main.py`, các file kết quả sẽ được tạo trong thư mục `output/`. Mỗi file bao gồm:
* **Ma trận lời giải**: Bảng Sudoku hoàn chỉnh đã được điền số.
* **Thông số đi kèm**: Thời gian, Số nút, Bộ nhớ.

### 2. Phân tích hiệu năng (Benchmarking)
Sử dụng `benchmark.py` để có cái nhìn tổng quan về sức mạnh thuật toán trên toàn bộ tập dữ liệu mẫu. Các thông số được đo lường bao gồm:
* **Duration**: Thời gian thực thi thực tế (tính bằng giây).
* **Nodes Expanded**: Tổng số trạng thái thuật toán đã duyệt qua (thể hiện độ phức tạp của bài toán).
* **Memory Usage**: Lượng bộ nhớ tiêu tốn trong quá trình giải (tính bằng KB).