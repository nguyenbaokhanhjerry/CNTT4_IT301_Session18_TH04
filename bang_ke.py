"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    # Kiểm tra số bưu cục
    try:
        office_number = int(office_text)
    except ValueError:
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))

    if office_number < 1 or office_number > len(offices):
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))

    # Kiểm tra mã bưu phẩm
    code = code.strip().upper()

    if len(code) != 6 or code[:2] != "VP" or not code[2:].isdigit():
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    # Kiểm tra mã đã tồn tại
    for office in offices:
        for parcel in office[1]:
            if parcel[1] == code:
                raise ValueError("Mã bưu phẩm đã có: %s" % code)

    # Kiểm tra giờ
    time = check_time(time_text)

    # Kiểm tra giờ không sớm hơn bưu phẩm cuối
    parcels = offices[office_number - 1][1]

    if len(parcels) > 0 and time < parcels[-1][0]:
        raise ValueError(
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (%s)"
            % parcels[-1][0]
        )

    parcels.append((time, code))

    return code, offices[office_number - 1][0]


def merge_two(left, right):
    result = []
    i = 0
    j = 0
    count = 0

    while i < len(left) and j < len(right):
        count += 1

        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result, count


def merge_all(offices):
    result = []
    total_count = 0

    for office in offices:
        result, count = merge_two(result, office[1])
        total_count += count

    return result, total_count


def in_window(offices, start_text, end_text):
    start = check_time(start_text)
    end = check_time(end_text)

    if start > end:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    rows, count = merge_all(offices)

    result = []

    for parcel in rows:
        if start <= parcel[0] <= end:
            result.append(parcel)

    return result