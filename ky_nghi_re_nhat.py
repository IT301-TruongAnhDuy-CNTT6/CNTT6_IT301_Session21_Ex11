"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError("số đêm phải lớn hơn 0")."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")
    if k > len(nightly):
        return []

    total = 0
    for i in range(k):
        total += nightly[i]

    totals = [total]
    for i in range(k, len(nightly)):
        # Cửa sổ trượt: cộng đêm mới và trừ đêm vừa rời khỏi cửa sổ.
        total += nightly[i] - nightly[i - k]
        totals.append(total)

    return totals


def _cheapest_from_totals(totals):
    if not totals:
        return None

    cheapest_day = 0
    cheapest_total = totals[0]
    for day in range(1, len(totals)):
        # Chỉ thay khi rẻ hơn, nên khi bằng giá sẽ giữ ngày nhận phòng sớm nhất.
        if totals[day] < cheapest_total:
            cheapest_day = day
            cheapest_total = totals[day]

    return cheapest_day, cheapest_total


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất, bằng giá thì lấy ngày sớm nhất; không có kỳ nào thì None."""
    return _cheapest_from_totals(window_totals(nightly, k))


def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt budget."""
    totals = window_totals(nightly, k)
    return [day for day, total in enumerate(totals) if total <= budget]


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    totals = window_totals(nightly, k)
    if not totals:
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]

    cheapest_day, cheapest_total = _cheapest_from_totals(totals)
    within_budget = [day for day, total in enumerate(totals) if total <= budget]
    days_text = ", ".join(str(day) for day in within_budget) if within_budget else "không có ngày nào"

    return [
        f"{k} đêm rẻ nhất: nhận ngày {cheapest_day}, tổng {cheapest_total}",
        f"Vừa ngân sách {budget}: nhận ngày {days_text}",
    ]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
