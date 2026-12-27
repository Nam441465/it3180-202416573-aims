def search_by_category(items, category):
    """Tìm đĩa DVD theo thể loại (không phân biệt hoa thường)."""
    return [dvd for dvd in items if dvd.category.lower() == category.lower()]


def search_by_title(items, keyword):
    """Tìm đĩa DVD theo từ khóa tiêu đề (không phân biệt hoa thường)."""
    return [dvd for dvd in items if keyword.lower() in dvd.title.lower()]
