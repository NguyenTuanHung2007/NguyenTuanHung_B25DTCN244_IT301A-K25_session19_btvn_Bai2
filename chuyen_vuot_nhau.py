"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""

# Giờ đến dạng "HH:MM" so sánh trực tiếp theo chuỗi vẫn đúng thứ tự thời gian
# (độ dài cố định, đủ hai chữ số cho giờ và phút), nên không cần đổi sang phút.


def count_overtakes_v1(arrivals):
    """Số cặp (i < j) mà chuyến i (xuất bến trước) đến nơi muộn hơn chuyến j; không sửa arrivals.

    Giải pháp 1 — duyệt mọi cặp: với mỗi chuyến i, so với mọi chuyến j phía sau,
    đếm khi giờ đến của i lớn hơn hẳn của j (cùng giờ không tính).
    Ý tưởng: chỉ so sánh trực tiếp từng cặp, không đổi thứ tự dữ liệu.
    Độ phức tạp: thời gian O(n^2), bộ nhớ phụ O(1).
    """
    n = len(arrivals)
    total = 0
    for i in range(n - 1):          # chuyến xuất bến trước
        for j in range(i + 1, n):   # chuyến xuất bến sau
            if arrivals[i] > arrivals[j]:
                total += 1
    return total


def _dem_tron(nua_trai, nua_phai):
    """Trộn hai nửa đã xếp, đồng thời đếm cặp vượt nhau giữa hai nửa.

    Mỗi lần lấy một phần tử bên PHÁI, mọi phần tử bên trái chưa lấy
    đều lớn hơn nó: mỗi phần tử đó tạo đúng một cặp vượt với phần tử này.
    Trả về (danh sách đã trộn, số cặp giữa hai nửa). Không dùng sort().
    """
    ket_qua = []
    i = j = 0
    dem = 0
    while i < len(nua_trai) and j < len(nua_phai):
        if nua_trai[i] <= nua_phai[j]:      # bằng nhau không phải vượt nhau
            ket_qua.append(nua_trai[i])
            i += 1
        else:
            # nua_trai[i..] đều đến muộn hơn nua_phai[j]: thêm hết vào đếm
            dem += len(nua_trai) - i
            ket_qua.append(nua_phai[j])
            j += 1
    ket_qua.extend(nua_trai[i:])
    ket_qua.extend(nua_phai[j:])
    return ket_qua, dem


def _chia_de_tri(arrivals):
    """Chia list thành hai nửa, đệ quy đếm; trả về (list đã xếp, số cặp vượt)."""
    if len(arrivals) <= 1:
        return list(arrivals), 0
    giua = len(arrivals) // 2
    trai, dem_trai = _chia_de_tri(arrivals[:giua])
    phai, dem_phai = _chia_de_tri(arrivals[giua:])
    da_tron, dem_tron = _dem_tron(trai, phai)
    return da_tron, dem_trai + dem_phai + dem_tron


def count_overtakes_v2(arrivals):
    """Như count_overtakes_v1 nhưng làm theo cách khác; không sửa arrivals.

    Giải pháp 2 — chia để trị kiểu sắp xếp trộn: đếm cặp vượt trong nửa trái,
    trong nửa phải, và số cặp "tréo" hai nửa khi trộn (mỗi lần lấy phần tử bên
    phải thì phần còn lại bên trái đều đến muộn hơn nó).
    Độ phức tạp: thời gian O(n log n), bộ nhớ phụ O(n).
    """
    return _chia_de_tri(arrivals)[1]


def overtake_report(arrivals):
    """Dòng báo cáo cho list giờ đến theo thứ tự xuất bến, dùng giải pháp đã chọn."""
    n = len(arrivals)
    if n == 0:
        return "Không có chuyến"
    so_cap = count_overtakes_v2(arrivals)
    if so_cap == 0:
        return "Không có cặp chuyến nào vượt nhau"
    return "Số cặp chuyến vượt nhau: %d trên %d cặp" % (so_cap, n * (n - 1) // 2)


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
