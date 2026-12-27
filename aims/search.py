def search_by_title(items, keyword):
    """Tìm đĩa DVD theo từ khóa tiêu đề."""
    return [dvd for dvd in items if keyword in dvd.title]
