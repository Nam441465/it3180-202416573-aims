def search_by_title(items, keyword):
    """Tìm đĩa DVD theo từ khóa tiêu đề (không phân biệt hoa thường)."""
    return [dvd for dvd in items if keyword.lower() in dvd.title.lower()]
