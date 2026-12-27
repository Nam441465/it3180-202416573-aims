# Sơ đồ Use Case – AIMS-mini

```mermaid
flowchart LR
    Customer(["Khách hàng"])
    subgraph AIMS["AIMS-mini"]
        UC1["Thêm DVD vào giỏ"]
        UC2["Xóa DVD khỏi giỏ"]
        UC3["Xem chi tiết giỏ & tổng tiền"]
        UC4["Tìm DVD theo tiêu đề"]
        UC5["Áp dụng giảm giá"]
    end
    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
    Customer --> UC5
```

- **Khách hàng:** thao tác trên giỏ hàng AIMS-mini (thêm/xóa tối đa 20 đĩa, xem danh sách & tổng tiền, tìm theo tiêu đề, áp dụng giảm giá).
