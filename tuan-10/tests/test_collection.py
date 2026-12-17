"""COL - Kiểm thử trang danh mục: hiển thị, sắp xếp, lọc, tải thêm."""

import pytest

from data.testdata import MIN_COLLECTION_CARDS


@pytest.mark.regression
def test_col_01_cards_and_price_valid(collection):
    """COL-01: Trang danh mục hiển thị đủ thẻ sản phẩm, mỗi thẻ có link và giá > 0."""
    assert collection.card_count() >= MIN_COLLECTION_CARDS, "Quá ít thẻ sản phẩm"
    assert len(collection.product_hrefs()) >= MIN_COLLECTION_CARDS, "Thiếu link tới trang sản phẩm"
    prices = collection.prices()
    assert prices, "Không đọc được giá sản phẩm"
    assert all(price > 0 for price in prices), f"Có giá bất thường: {prices}"


@pytest.mark.regression
def test_col_02_sort_price_ascending(collection):
    """COL-02: Sắp xếp 'Giá thấp đến cao' cho ra dãy giá tăng dần."""
    collection.sort_by("price-ascending")
    prices = collection.prices()[:10]
    assert prices == sorted(prices), f"Giá không tăng dần: {prices}"


@pytest.mark.regression
def test_col_03_sort_price_descending(collection):
    """COL-03: Sắp xếp 'Giá cao đến thấp' cho ra dãy giá giảm dần."""
    collection.sort_by("price-descending")
    prices = collection.prices()[:10]
    assert prices == sorted(prices, reverse=True), f"Giá không giảm dần: {prices}"


@pytest.mark.regression
def test_col_04_all_sort_options_present(collection):
    """COL-04: Danh sách chọn sắp xếp có đủ 6 tiêu chí như giao diện công bố."""
    options = collection.sort_options()
    expected = ["manual", "price-ascending", "price-descending",
                "title-ascending", "title-descending", "created-descending"]
    assert options == expected, f"Thiếu tiêu chí sắp xếp: {options}"


@pytest.mark.regression
def test_col_05_filter_groups_present(collection):
    """COL-05: Thanh lọc có ít nhất 5 nhóm và có nhiều lựa chọn để bấm."""
    titles = collection.filter_titles()
    assert len(titles) >= 5, f"Thanh lọc quá ít nhóm: {titles}"
    assert collection.filter_option_count() >= 5, "Thanh lọc không có lựa chọn nào"


@pytest.mark.regression
def test_col_06_size_filter_options_render(collection):
    """COL-06: Nhóm lọc 'Kích cỡ' hiển thị đủ danh sách size của shop.

    Ghi chú: thao tác CHỌN lọc chưa kiểm chứng được (xem mục COL-06 trong
    testcases.md - trạng thái BLOCKED), nên ở đây chỉ khẳng định giao diện lọc.
    """
    options = collection.size_filter_options()
    assert options, "Nhóm lọc Kích cỡ không có lựa chọn nào"
    assert all(option.isdigit() for option in options), f"Lựa chọn size lạ: {options}"
    assert "38" in options, f"Thiếu size 38 trong bộ lọc: {options}"


@pytest.mark.regression
def test_col_07_load_more_appends_products(collection):
    """COL-07: Nút tải thêm nối thêm sản phẩm vào danh sách hiện tại."""
    if not collection.load_more_visible():
        pytest.skip("Trang danh mục này hiện có ít sản phẩm, không có nút tải thêm")
    before = collection.load_more()
    after = collection.card_count()
    assert after > before, f"Bấm tải thêm nhưng số sản phẩm không tăng ({before} -> {after})"
